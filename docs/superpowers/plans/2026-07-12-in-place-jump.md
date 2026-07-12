# Minty In-Place Jump Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace Minty's forward-reading jump with a regenerated five-frame vertical in-place jump, then package it together with the approved idle and V2 look-direction candidates.

**Architecture:** Generate the full five-pose strip as one coherent image grounded by the canonical Minty frame and current row. Use hatch-pet deterministic extraction to recover complete poses, normalize them with one shared scale, align the vertical axis, and replace only atlas row 4 before final cleanup and V2 validation.

**Tech Stack:** Codex built-in image generation, Python 3.14, Pillow, hatch-pet scripts, WebP/PNG/GIF, Git.

## Global Constraints

- Row 4 contains exactly five used `192x208` cells; columns 5-7 remain fully transparent.
- Frame order is anticipation, lift, apex, descent, landing; timings remain `140, 140, 140, 140, 280 ms`.
- Torso, waist, and shoe horizontal centers remain on one vertical axis within 1-2 final pixels.
- Takeoff and landing use the same shoe center and ground baseline.
- No forward step, one-leg reach, sideways knee tuck, whole-sprite tilt, or scale-based jump motion.
- No floor, shadow, dust, landing mark, impact burst, speed line, text, or detached effect.
- Regenerate the complete five-frame row; never patch or splice an individual pose.
- Preserve Minty's current face, mint-silver hair, screen-left teal ornament, outfit, proportions, and painterly style.
- Final atlas remains `1536x2288`, `8x11`, transparent, and `spriteVersionNumber: 2`.

---

### Task 1: Generate the coherent five-pose jump strip

**Files:**
- Create: `qa/source-strips/jumping-generated.png`
- Create: `qa/jumping-generation-prompt.md`
- Reference: `spritesheet.webp`
- Reference: `docs/superpowers/specs/2026-07-12-in-place-jump-design.md`

**Interfaces:**
- Consumes: `/private/tmp/minty-motion-v2/frames-idle-v3-clean/idle/00.png` and `/private/tmp/minty-motion-v2/qa/jumping-current-frames.png`.
- Produces: one flat-magenta source strip with exactly five separated complete poses at `qa/source-strips/jumping-generated.png`.

- [ ] **Step 1: Save the authoritative generation prompt**

Write `qa/jumping-generation-prompt.md` with the exact five-pose sequence and every approved constraint, naming frame 3 as the highest point and requiring symmetric legs beneath the torso in all airborne frames.

- [ ] **Step 2: Generate one complete five-pose row**

Use built-in image generation with the canonical idle cell and current jump row as references. Require a flat `#FF00FF` background, exactly five non-overlapping full-body poses, and no labels, grid, floor, shadow, or effects.

- [ ] **Step 3: Persist and inspect the selected source**

Copy the selected PNG without pixel modification and confirm:

```bash
file qa/source-strips/jumping-generated.png
```

Expected: one PNG containing five separated pose groups. Reject the entire row if any pose has a forward foot, lateral knee tuck, changed ornament side, crop, detached effect, or identity drift.

### Task 2: Extract, normalize, and prove vertical-axis motion

**Files:**
- Create: `qa/jumping-review.json`
- Create: `qa/jumping-motion.json`
- Create: `qa/jumping-frames.png`
- Modify: `assets/previews/jumping.gif`
- Temporary: `/private/tmp/minty-motion-v2/jump-final/decoded/jumping.png`
- Temporary: `/private/tmp/minty-motion-v2/jump-final/frames/jumping/*.png`

**Interfaces:**
- Consumes: `qa/source-strips/jumping-generated.png`.
- Produces: five transparent `192x208` cells and evidence for pose count, vertical order, horizontal center, ground baseline, and unused-cell transparency.

- [ ] **Step 1: Extract the five complete pose groups**

```bash
mkdir -p /private/tmp/minty-motion-v2/jump-final/decoded
cp qa/source-strips/jumping-generated.png /private/tmp/minty-motion-v2/jump-final/decoded/jumping.png
PYTHON=/Users/somnusochi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3
HATCH=/Users/somnusochi/.codex/skills/hatch-pet
"$PYTHON" "$HATCH/scripts/extract_strip_frames.py" \
  --decoded-dir /private/tmp/minty-motion-v2/jump-final/decoded \
  --output-dir /private/tmp/minty-motion-v2/jump-final/frames \
  --states jumping \
  --method auto
```

Expected: exactly `00.png` through `04.png`.

- [ ] **Step 2: Run frame structure inspection**

```bash
"$PYTHON" "$HATCH/scripts/inspect_frames.py" \
  --frames-root /private/tmp/minty-motion-v2/jump-final/frames \
  --json-out qa/jumping-review.json \
  --states jumping \
  --require-components
```

Expected: `errors` is empty; warnings receive visual review.

- [ ] **Step 3: Measure and record the jump axis**

Use Pillow to write `qa/jumping-motion.json` with each frame's alpha bounding box, sprite center x, lower-body center x, top y, and bottom y. Require exactly five frames, maximum center-x deviation `<=2 px`, takeoff bottom equal to landing bottom, and frame index `2` having the smallest top y.

- [ ] **Step 4: Create the labeled sheet and GIF**

Build `qa/jumping-frames.png` on a neutral checker background and replace `assets/previews/jumping.gif` using durations `140, 140, 140, 140, 280 ms`. Reject the source if playback shows horizontal travel, size popping, sideways leg motion, the wrong apex, or a takeoff/landing jump.

### Task 3: Assemble the final V2 atlas

**Files:**
- Modify: `spritesheet.webp`
- Modify: `assets/contact-sheet.png`
- Modify: `assets/look-directions.png`
- Modify: `assets/previews/look-directions.gif`
- Modify: `qa/chroma-despill.json`
- Modify: `qa/look-continuity.json`
- Modify: `qa/validation-v2.json`

**Interfaces:**
- Consumes: the five approved jumping cells and `/private/tmp/minty-motion-v2/generated/spritesheet-idle-look-v5-raw.png`.
- Produces: the final cleaned `1536x2288` v2 atlas and synchronized QA media.

- [ ] **Step 1: Replace only row 4 in the raw atlas**

Copy the approved idle/look candidate, clear all eight row-4 cells, alpha-composite jumping frames `00-04` into columns `0-4`, and leave columns `5-7` transparent.

- [ ] **Step 2: Run the single final chroma cleanup**

```bash
"$PYTHON" "$HATCH/scripts/despill_chroma_edges.py" \
  /private/tmp/minty-motion-v2/jump-final/spritesheet-final-raw.png \
  --output /private/tmp/minty-motion-v2/jump-final/spritesheet-final.png \
  --webp-output spritesheet.webp \
  --chroma-key '#FF00FF' \
  --json-out qa/chroma-despill.json
```

Expected: `ok: true`; do not run another cleanup after success.

- [ ] **Step 3: Validate the exact V2 contract**

```bash
"$PYTHON" "$HATCH/scripts/validate_atlas.py" \
  spritesheet.webp \
  --json-out qa/validation-v2.json \
  --chroma-key '#FF00FF' \
  --require-v2
```

Expected: `ok: true`, `1536x2288`, 11 rows, no errors, and unused jumping columns transparent.

- [ ] **Step 4: Regenerate synchronized QA media**

```bash
"$PYTHON" "$HATCH/scripts/make_contact_sheet.py" spritesheet.webp --output assets/contact-sheet.png
"$PYTHON" "$HATCH/scripts/make_direction_qa_sheet.py" spritesheet.webp --output assets/look-directions.png
"$PYTHON" "$HATCH/scripts/measure_direction_continuity.py" spritesheet.webp --json-out qa/look-continuity.json
```

Replace `assets/previews/look-directions.gif` from the final 16 cells using clockwise order and `180 ms` per frame.

### Task 4: Final completion audit

**Files:**
- Verify: `pet.json`
- Verify: `README.md`
- Verify: `README.zh-CN.md`
- Verify: all modified assets and QA reports.

**Interfaces:**
- Consumes: all Task 1-3 outputs.
- Produces: an evidence-backed final verdict and reviewable diff.

- [ ] **Step 1: Verify manifest and dimensions**

```bash
jq -e '.spriteVersionNumber == 2 and .spritesheetPath == "spritesheet.webp"' pet.json
sips -g pixelWidth -g pixelHeight spritesheet.webp
```

Expected: jq exits `0`; dimensions are `1536x2288`.

- [ ] **Step 2: Inspect final visual evidence**

Inspect `assets/contact-sheet.png`, `assets/previews/idle.gif`, `assets/previews/waving.gif`, `assets/previews/jumping.gif`, and `assets/previews/look-directions.gif`. Confirm no identity drift, wrong action, missing frame, clipping, size pop, or horizontal jump travel.

- [ ] **Step 3: Validate source and repository hygiene**

```bash
"$PYTHON" -m py_compile tools/register_look_by_shoes.py
if command -v ruff >/dev/null 2>&1; then ruff check tools/register_look_by_shoes.py; fi
git diff --check
git status --short
```

Expected: compile, optional lint, and diff check pass; status contains only intended pet assets, QA evidence, docs, and helper changes.

- [ ] **Step 4: Present evidence before declaring completion**

Show `qa/jumping-frames.png`, `assets/previews/jumping.gif`, `assets/look-directions.png`, and `assets/previews/look-directions.gif`. Only mark the goal complete after user-visible assets and deterministic reports agree.
