# Minty — Codex Pet

[中文说明](README.zh-CN.md)

Minty is a mint-haired animated companion for Codex. She runs alongside your tasks, works on a tiny laptop, waits for your input, and reviews changes with a magnifying glass.

> An unofficial community pet template. This project is not affiliated with or endorsed by OpenAI.

## Animation preview

| Codex state | Preview | What Minty does |
| --- | --- | --- |
| `idle` | <img src="assets/previews/idle.gif" width="192" alt="Minty idle animation"> | Breathes, blinks, and waits quietly. |
| `running-right` | <img src="assets/previews/running-right.gif" width="192" alt="Minty running right animation"> | Runs to the right. |
| `running-left` | <img src="assets/previews/running-left.gif" width="192" alt="Minty running left animation"> | Runs to the left. |
| `waving` | <img src="assets/previews/waving.gif" width="192" alt="Minty waving animation"> | Greets you with a wave. |
| `jumping` | <img src="assets/previews/jumping.gif" width="192" alt="Minty jumping animation"> | Jumps with excitement. |
| `failed` | <img src="assets/previews/failed.gif" width="192" alt="Minty failed animation"> | Reacts when a task fails. |
| `waiting` | <img src="assets/previews/waiting.gif" width="192" alt="Minty waiting animation"> | Waits for approval or input. |
| `running` | <img src="assets/previews/running.gif" width="192" alt="Minty working animation"> | Works on a tiny laptop while Codex is busy. |
| `review` | <img src="assets/previews/review.gif" width="192" alt="Minty review animation"> | Inspects changes with a magnifying glass. |

## Install

### One command

```bash
git clone https://github.com/somnusochi/minty-codex-pet.git
cd minty-codex-pet
./install.sh
```

Restart Codex after installation, then select **Minty — Codex Pet** from the pet picker.

### Manual installation

Copy both files into the same pet directory:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/pets/minty-codex-pet"
cp pet.json spritesheet.webp "${CODEX_HOME:-$HOME/.codex}/pets/minty-codex-pet/"
```

## Pet package

```text
minty-codex-pet/
├── pet.json
└── spritesheet.webp
```

The atlas uses the Codex custom-pet contract: 8 columns × 9 rows, with `192×208` cells and transparent unused cells. The packaged atlas is `1536×1872` and has been validated without geometry or transparency errors.

<details>
<summary>View the complete sprite atlas contact sheet</summary>

![Minty sprite atlas contact sheet](assets/contact-sheet.png)

</details>

## License

Released under the [MIT License](LICENSE). You may reuse and adapt the template and artwork while keeping the license notice.

