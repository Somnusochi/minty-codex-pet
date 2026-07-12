# Minty V2 look mechanics

## Identity lock

- Preserve the existing polished high-resolution chibi anime rendering, compact full-body proportions, large teal-green eyes, tiny nose and mouth, and calm friendly expression.
- Preserve the waist-length wavy mint hair, its pale translucent tips, the teal-and-white ChatGPT swirl ornament pinned on the viewer-left side of the bangs, the white-and-mint layered dress, dark teal edging, sleeve cuffs, chest and waist decorations, and white-mint shoes.
- The laptop and magnifying glass belong to work/review states, not to the neutral identity. Do not introduce either prop in look directions.
- No new accessories, symbols, text, effects, shadows, or scenery.

## Natural gaze mechanism

The eyes lead. The head follows with a small anatomically natural pitch or yaw, then the upper torso follows by only a few degrees. The planted feet, skirt hem center, lower torso, overall scale, and baseline remain fixed. The hair ornament stays rigidly attached to the head. Bangs follow the head immediately; the long side and back hair lag slightly and compress on the turning side while opening subtly on the opposite side. Do not rotate or tilt the complete sprite.

## Cardinal pose families

- `000 up`: broadly frontal face; pupils rise clearly, upper eyelids open slightly, chin lifts a little, and the upper hair framing opens without moving the feet or skirt.
- `090 screen-right`: pupils and nose move visibly to the viewer-right of head center; the face and chin turn right, the viewer-left cheek becomes slightly more visible, the far hair mass compresses, and the ornament remains attached in correct perspective.
- `180 down`: broadly frontal face; pupils lower, upper eyelids soften, chin tucks, and the upper torso follows slightly while the lower body stays planted.
- `270 screen-left`: the exact semantic inverse of `090`; pupils and nose move visibly to the viewer-left of head center, the face and chin turn left, and hair overlap/occlusion reverses naturally without mirroring the ornament to the wrong side.

## Motion budget and continuity

Each 22.5-degree step changes the pupils first, then head angle, then hair overlap by a similar small amount. Head size, eye design, ornament shape, skirt width, foot position, and body height stay constant. The loop must progress smoothly through `157.5 -> 180`, `337.5 -> 000`, with no snap, scale pop, identity drift, prop appearance, or side reversal.

## Decision log

- Use the existing Minty atlas as the source because it contains the complete approved nine-row character set.
- Preserve the approved locomotion, failed, waiting, running, and review rows while replacing the separately approved idle, waving, and vertical-jumping rows.
- Generate rows 9-10 as complete coherent direction families, then use only shared whole-frame scale and registration corrections; never patch a direction cell or replace a body part.
- Upgrade the repository package in place as `minty-codex-pet` while keeping the original nine animation rows.
- Use eye-led head motion with restrained hair and torso follow-through because it matches the humanoid construction and keeps the character readable at 192x208.
