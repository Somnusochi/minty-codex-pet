#!/usr/bin/env python3
"""Apply deterministic registration fixes to selected Codex pet atlas rows."""

from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

from PIL import Image


CELL_WIDTH = 192
CELL_HEIGHT = 208
ATLAS_COLUMNS = 8
ATLAS_ROWS = 11


def alpha_bbox(cell: Image.Image) -> tuple[int, int, int, int]:
    bbox = cell.getchannel("A").getbbox()
    if bbox is None:
        raise ValueError("cannot refine an empty frame")
    return bbox


def lower_body_centroid_x(cell: Image.Image, minimum_y: int = 140) -> float:
    alpha = cell.getchannel("A")
    weighted_x = 0.0
    weight = 0.0
    for y in range(minimum_y, CELL_HEIGHT):
        for x in range(CELL_WIDTH):
            value = alpha.getpixel((x, y))
            if value <= 16:
                continue
            weighted_x += x * value
            weight += value
    if not weight:
        raise ValueError("jump frame has no lower-body pixels")
    return weighted_x / weight


def translate(cell: Image.Image, dx: int, dy: int) -> Image.Image:
    output = Image.new("RGBA", cell.size, (0, 0, 0, 0))
    output.alpha_composite(cell, (dx, dy))
    return output


def scale_visible(
    cell: Image.Image,
    scale: float,
    *,
    preserve_bottom: bool,
) -> tuple[Image.Image, dict[str, object]]:
    source_bbox = alpha_bbox(cell)
    left, top, right, bottom = source_bbox
    sprite = cell.crop(source_bbox)
    resized = sprite.resize(
        (
            max(1, round(sprite.width * scale)),
            max(1, round(sprite.height * scale)),
        ),
        Image.Resampling.LANCZOS,
    )

    center_x = (left + right) / 2
    target_left = round(center_x - resized.width / 2)
    if preserve_bottom:
        target_top = bottom - resized.height
    else:
        center_y = (top + bottom) / 2
        target_top = round(center_y - resized.height / 2)

    target_right = target_left + resized.width
    target_bottom = target_top + resized.height
    if target_left < 0 or target_top < 0:
        raise ValueError(f"scaled sprite would clip at ({target_left}, {target_top})")
    if target_right > CELL_WIDTH or target_bottom > CELL_HEIGHT:
        raise ValueError(
            f"scaled sprite would clip at ({target_right}, {target_bottom})"
        )

    output = Image.new("RGBA", cell.size, (0, 0, 0, 0))
    output.alpha_composite(resized, (target_left, target_top))
    return output, {
        "source_bbox": list(source_bbox),
        "output_bbox": list(alpha_bbox(output)),
        "scale": scale,
        "anchor": "shoe-bottom" if preserve_bottom else "sprite-center",
    }


def replace_cell(atlas: Image.Image, row: int, column: int, cell: Image.Image) -> None:
    left = column * CELL_WIDTH
    top = row * CELL_HEIGHT
    atlas.paste((0, 0, 0, 0), (left, top, left + CELL_WIDTH, top + CELL_HEIGHT))
    atlas.alpha_composite(cell, (left, top))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--atlas", required=True)
    parser.add_argument("--look-row-9", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--webp-output")
    parser.add_argument("--json-out", required=True)
    parser.add_argument("--jump-json-out")
    parser.add_argument("--jump-scale", type=float, default=1.025)
    parser.add_argument("--wave-frame", type=int, default=2)
    parser.add_argument("--wave-dx", type=int, default=9)
    parser.add_argument("--look-bottom", type=int, default=203)
    parser.add_argument(
        "--align-look-row-10",
        action="store_true",
        help="align every existing row-10 frame to --look-bottom",
    )
    args = parser.parse_args()

    with Image.open(args.atlas) as opened:
        atlas = opened.convert("RGBA")
    expected_size = (CELL_WIDTH * ATLAS_COLUMNS, CELL_HEIGHT * ATLAS_ROWS)
    if atlas.size != expected_size:
        raise SystemExit(f"atlas must be {expected_size}; got {atlas.size}")

    report: dict[str, object] = {
        "jump_scale": args.jump_scale,
        "jump_frames": [],
        "wave": {},
        "look_row_9": [],
        "look_row_10": [],
    }

    jump_row = 4
    refined_jump_cells: list[Image.Image] = []
    for column in range(5):
        box = (
            column * CELL_WIDTH,
            jump_row * CELL_HEIGHT,
            (column + 1) * CELL_WIDTH,
            (jump_row + 1) * CELL_HEIGHT,
        )
        cell = atlas.crop(box)
        refined, frame_report = scale_visible(
            cell,
            args.jump_scale,
            preserve_bottom=column in (0, 4),
        )
        frame_report["index"] = column
        report["jump_frames"].append(frame_report)
        refined_jump_cells.append(refined)
        replace_cell(atlas, jump_row, column, refined)

    wave_row = 3
    wave_box = (
        args.wave_frame * CELL_WIDTH,
        wave_row * CELL_HEIGHT,
        (args.wave_frame + 1) * CELL_WIDTH,
        (wave_row + 1) * CELL_HEIGHT,
    )
    wave_cell = atlas.crop(wave_box)
    wave_source_bbox = alpha_bbox(wave_cell)
    wave_refined = translate(wave_cell, args.wave_dx, 0)
    report["wave"] = {
        "index": args.wave_frame,
        "translation": [args.wave_dx, 0],
        "source_bbox": list(wave_source_bbox),
        "output_bbox": list(alpha_bbox(wave_refined)),
    }
    replace_cell(atlas, wave_row, args.wave_frame, wave_refined)

    with Image.open(args.look_row_9) as opened:
        look_row = opened.convert("RGBA")
    if look_row.size != (CELL_WIDTH * ATLAS_COLUMNS, CELL_HEIGHT):
        raise SystemExit(
            "look row 9 must be "
            f"{CELL_WIDTH * ATLAS_COLUMNS}x{CELL_HEIGHT}; got {look_row.size}"
        )

    for column in range(ATLAS_COLUMNS):
        cell = look_row.crop(
            (
                column * CELL_WIDTH,
                0,
                (column + 1) * CELL_WIDTH,
                CELL_HEIGHT,
            )
        )
        source_bbox = alpha_bbox(cell)
        dy = args.look_bottom - source_bbox[3]
        refined = translate(cell, 0, dy)
        output_bbox = alpha_bbox(refined)
        report["look_row_9"].append(
            {
                "index": column,
                "translation": [0, dy],
                "source_bbox": list(source_bbox),
                "output_bbox": list(output_bbox),
            }
        )
        replace_cell(atlas, 9, column, refined)

    if args.align_look_row_10:
        for column in range(ATLAS_COLUMNS):
            box = (
                column * CELL_WIDTH,
                10 * CELL_HEIGHT,
                (column + 1) * CELL_WIDTH,
                11 * CELL_HEIGHT,
            )
            cell = atlas.crop(box)
            source_bbox = alpha_bbox(cell)
            dy = args.look_bottom - source_bbox[3]
            refined = translate(cell, 0, dy)
            output_bbox = alpha_bbox(refined)
            report["look_row_10"].append(
                {
                    "index": column,
                    "translation": [0, dy],
                    "source_bbox": list(source_bbox),
                    "output_bbox": list(output_bbox),
                }
            )
            replace_cell(atlas, 10, column, refined)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(output_path)
    if args.webp_output:
        webp_path = Path(args.webp_output)
        webp_path.parent.mkdir(parents=True, exist_ok=True)
        atlas.save(webp_path, format="WEBP", lossless=True, quality=100, method=6, exact=True)

    report["ok"] = True
    report_path = Path(args.json_out)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if args.jump_json_out:
        labels = ["anticipation", "lift", "apex", "descent", "landing"]
        jump_frames: list[dict[str, object]] = []
        for index, cell in enumerate(refined_jump_cells):
            bbox = alpha_bbox(cell)
            jump_frames.append(
                {
                    "index": index,
                    "label": labels[index],
                    "bbox": list(bbox),
                    "spriteCenterX": round((bbox[0] + bbox[2]) / 2, 2),
                    "lowerBodyCentroidX": round(lower_body_centroid_x(cell), 2),
                    "top": bbox[1],
                    "bottom": bbox[3],
                }
            )
        sprite_centers = [float(frame["spriteCenterX"]) for frame in jump_frames]
        lower_centers = [float(frame["lowerBodyCentroidX"]) for frame in jump_frames]
        jump_report = {
            "ok": (
                max(sprite_centers) - min(sprite_centers) <= 1
                and max(lower_centers) - min(lower_centers) <= 2
                and jump_frames[0]["bottom"] == jump_frames[4]["bottom"]
                and jump_frames[2]["bottom"]
                < min(jump_frames[1]["bottom"], jump_frames[3]["bottom"])
            ),
            "frameCount": len(jump_frames),
            "maxSpriteCenterRange": round(max(sprite_centers) - min(sprite_centers), 2),
            "maxLowerBodyCenterRange": round(max(lower_centers) - min(lower_centers), 2),
            "medianLowerBodyCenterX": round(statistics.median(lower_centers), 2),
            "takeoffLandingBottomEqual": (
                jump_frames[0]["bottom"] == jump_frames[4]["bottom"]
            ),
            "semanticApexFrameIndex": 2,
            "frames": jump_frames,
            "note": (
                "The row is enlarged with one shared scale. Ground frames preserve "
                "the shoe baseline; airborne frames preserve the sprite center."
            ),
        }
        jump_report_path = Path(args.jump_json_out)
        jump_report_path.parent.mkdir(parents=True, exist_ok=True)
        jump_report_path.write_text(
            json.dumps(jump_report, indent=2) + "\n", encoding="utf-8"
        )
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
