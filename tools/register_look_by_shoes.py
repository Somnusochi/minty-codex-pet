#!/usr/bin/env python3
"""Register complete generated look frames by their shoe centers and soles."""

from __future__ import annotations

import argparse
import json
import statistics
from collections import deque
from pathlib import Path

from PIL import Image


CELL_WIDTH = 192
CELL_HEIGHT = 208
FRAME_COUNT = 8
ROW_WIDTH = CELL_WIDTH * FRAME_COUNT


def shoe_mask(cell: Image.Image) -> set[tuple[int, int]]:
    points: set[tuple[int, int]] = set()
    rgba = cell.convert("RGBA")
    for y in range(170, CELL_HEIGHT):
        for x in range(60, 132):
            red, green, blue, alpha = rgba.getpixel((x, y))
            if (
                alpha > 64
                and red < 165
                and green > 35
                and blue > 30
                and green >= red * 0.70
                and blue >= red * 0.55
            ):
                points.add((x, y))
    return points


def components(points: set[tuple[int, int]]) -> list[list[tuple[int, int]]]:
    remaining = set(points)
    result: list[list[tuple[int, int]]] = []
    while remaining:
        start = remaining.pop()
        queue: deque[tuple[int, int]] = deque([start])
        group = [start]
        while queue:
            x, y = queue.popleft()
            for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    queue.append(neighbor)
                    group.append(neighbor)
        if len(group) >= 5:
            result.append(group)
    return sorted(result, key=len, reverse=True)


def shoe_geometry(cell: Image.Image) -> dict[str, float | int | list[int]]:
    points = shoe_mask(cell)
    if not points:
        raise SystemExit("could not identify shoes in generated look frame")

    # Measure a bottom-relative sole band instead of selecting components with
    # an absolute y cutoff. Generated shoes contain several detached antialias
    # islands; an integer vertical registration used to make an island cross
    # the cutoff, changing the measured center after the translation itself.
    bottom = max(y for _, y in points) + 1
    sole_points = [(x, y) for x, y in points if y >= bottom - 6]
    left_points = [(x, y) for x, y in sole_points if x < CELL_WIDTH // 2]
    right_points = [(x, y) for x, y in sole_points if x >= CELL_WIDTH // 2]
    if len(left_points) < 5 or len(right_points) < 5:
        raise SystemExit("could not identify both shoes in generated look frame")
    left = min(x for x, _ in sole_points)
    top = min(y for _, y in sole_points)
    right = max(x for x, _ in sole_points) + 1
    return {
        "bbox": [left, top, right, bottom],
        "center_x": (left + right) / 2,
        "bottom": bottom,
    }


def translate(cell: Image.Image, dx: int, dy: int) -> Image.Image:
    output = Image.new("RGBA", cell.size, (0, 0, 0, 0))
    output.alpha_composite(cell.convert("RGBA"), (dx, dy))
    return output


def scale_visible(cell: Image.Image, scale: float, target_bottom: int) -> Image.Image:
    if abs(scale - 1.0) < 1e-9:
        return cell.convert("RGBA")
    rgba = cell.convert("RGBA")
    bbox = rgba.getchannel("A").getbbox()
    if bbox is None:
        raise SystemExit("cannot scale an empty look frame")
    sprite = rgba.crop(bbox)
    width = max(1, round(sprite.width * scale))
    height = max(1, round(sprite.height * scale))
    if width > CELL_WIDTH or height > target_bottom:
        raise SystemExit(
            f"scaled look frame would not fit: {width}x{height} in {CELL_WIDTH}x{target_bottom}"
        )
    sprite = sprite.resize((width, height), Image.Resampling.LANCZOS)
    output = Image.new("RGBA", rgba.size, (0, 0, 0, 0))
    output.alpha_composite(sprite, ((CELL_WIDTH - width) // 2, target_bottom - height))
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--json-out", required=True)
    parser.add_argument("--target-center-x", type=float, default=96.0)
    parser.add_argument("--target-bottom", type=int, default=202)
    parser.add_argument("--target-median-height", type=float)
    args = parser.parse_args()

    row_path = Path(args.row).expanduser().resolve()
    output_path = Path(args.output).expanduser().resolve()
    json_path = Path(args.json_out).expanduser().resolve()
    with Image.open(row_path) as opened:
        row = opened.convert("RGBA")
    if row.size != (ROW_WIDTH, CELL_HEIGHT):
        raise SystemExit(
            f"look row must be {ROW_WIDTH}x{CELL_HEIGHT}; got {row.width}x{row.height}"
        )

    source_cells = [
        row.crop((index * CELL_WIDTH, 0, (index + 1) * CELL_WIDTH, CELL_HEIGHT))
        for index in range(FRAME_COUNT)
    ]
    heights = []
    for cell in source_cells:
        bbox = cell.getchannel("A").getbbox()
        if bbox is None:
            raise SystemExit("look row contains an empty frame")
        heights.append(bbox[3] - bbox[1])
    source_median_height = statistics.median(heights)
    shared_scale = (
        args.target_median_height / source_median_height
        if args.target_median_height is not None
        else 1.0
    )

    output = Image.new("RGBA", row.size, (0, 0, 0, 0))
    frames: list[dict[str, object]] = []
    for index, source_cell in enumerate(source_cells):
        left = index * CELL_WIDTH
        cell = scale_visible(source_cell, shared_scale, args.target_bottom)
        before = shoe_geometry(cell)
        dx = round(args.target_center_x - float(before["center_x"]))
        dy = args.target_bottom - int(before["bottom"])
        registered = translate(cell, dx, dy)
        after = shoe_geometry(registered)
        output.alpha_composite(registered, (left, 0))
        frames.append(
            {
                "index": index,
                "translation": [dx, dy],
                "before": before,
                "after": after,
            }
        )

    center_errors = [abs(float(frame["after"]["center_x"]) - args.target_center_x) for frame in frames]
    bottom_errors = [abs(int(frame["after"]["bottom"]) - args.target_bottom) for frame in frames]
    report = {
        "ok": max(center_errors) <= 0.5 and max(bottom_errors) == 0,
        "target": {"center_x": args.target_center_x, "bottom": args.target_bottom},
        "source_median_height": source_median_height,
        "target_median_height": args.target_median_height,
        "shared_scale": shared_scale,
        "frames": frames,
        "max_center_error": max(center_errors),
        "max_bottom_error": max(bottom_errors),
        "body_part_pixels_modified": abs(shared_scale - 1.0) >= 1e-9,
        "operation": (
            "whole-frame integer translation only"
            if abs(shared_scale - 1.0) < 1e-9
            else "whole-frame shared-scale resize and integer translation"
        ),
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    output.save(output_path)
    json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    if not report["ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
