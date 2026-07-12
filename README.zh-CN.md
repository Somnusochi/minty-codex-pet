# Minty — Codex 宠物

[English](README.md)

Minty 是一位薄荷绿长发的 Codex 动画伴侣。她会陪着任务奔跑、使用迷你笔记本工作、等待你的输入、拿起放大镜认真审查修改，并在 Codex 提供注视目标时使用 V2 方向帧转头。

> 这是非官方社区宠物模板，与 OpenAI 没有隶属或官方合作关系。

## 动画预览

| Codex 状态 | 动画 | Minty 的动作 |
| --- | --- | --- |
| `idle` | <img src="assets/previews/idle.gif" width="192" alt="Minty 待机动画"> | 呼吸、眨眼并安静待机。 |
| `running-right` | <img src="assets/previews/running-right.gif" width="192" alt="Minty 向右奔跑动画"> | 向右奔跑。 |
| `running-left` | <img src="assets/previews/running-left.gif" width="192" alt="Minty 向左奔跑动画"> | 向左奔跑。 |
| `waving` | <img src="assets/previews/waving.gif" width="192" alt="Minty 挥手动画"> | 挥手向你打招呼。 |
| `jumping` | <img src="assets/previews/jumping.gif" width="192" alt="Minty 跳跃动画"> | 开心地跳起来。 |
| `failed` | <img src="assets/previews/failed.gif" width="192" alt="Minty 失败动画"> | 任务失败时露出失落表情。 |
| `waiting` | <img src="assets/previews/waiting.gif" width="192" alt="Minty 等待动画"> | 等待你的授权或输入。 |
| `running` | <img src="assets/previews/running.gif" width="192" alt="Minty 工作动画"> | Codex 工作时使用迷你笔记本。 |
| `review` | <img src="assets/previews/review.gif" width="192" alt="Minty 审查动画"> | 使用放大镜仔细检查修改。 |

### 注视方向

Minty 的 V2 图集增加了 16 个顺时针注视方向，每格相差 22.5 度。第 9 行覆盖右半圈（`000°`–`157.5°`），第 10 行覆盖左半圈（`180°`–`337.5°`）。

| 图集序列 | 动画 | 方向范围 |
| --- | --- | --- |
| 第 9 行 | <img src="assets/previews/look-row-9.gif" width="192" alt="Minty 第 9 行右半圈注视方向"> | 向上 → 向右 → 右下 |
| 第 10 行 | <img src="assets/previews/look-row-10.gif" width="192" alt="Minty 第 10 行左半圈注视方向"> | 向下 → 向左 → 左上 |
| 完整循环 | <img src="assets/previews/look-directions.gif" width="192" alt="Minty 完整 16 方向光标注视预览"> | `000°` → `337.5°` 顺时针 |

## 安装

### 一条命令安装

```bash
git clone https://github.com/somnusochi/minty-codex-pet.git
cd minty-codex-pet
./install.sh
```

安装后重启 Codex，然后在宠物选择器中选择 **Minty — Codex Pet**。

### 手动安装

将两个宠物文件复制到同一个目录：

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/pets/minty-codex-pet"
cp pet.json spritesheet.webp "${CODEX_HOME:-$HOME/.codex}/pets/minty-codex-pet/"
```

精灵图遵循 Codex V2 自定义宠物格式：8 列 × 11 行，每格 `192×208`。第 0–8 行为九种标准动画，第 9–10 行为 16 个顺时针注视方向。最终图集尺寸为 `1536×2288`，`pet.json` 声明了 `spriteVersionNumber: 2`，并通过 V2 几何、透明度、色键及方向语义校验。

<details>
<summary>查看完整精灵图联系表</summary>

![Minty 完整精灵图联系表](assets/contact-sheet.png)

</details>

<details>
<summary>查看带标签的注视方向检查图</summary>

![Minty 注视方向检查图](assets/look-directions.png)

</details>

机器可读的 QA 报告保存在 [`qa/`](qa/) 目录中。

## 许可证

项目使用 [MIT License](LICENSE)。保留许可证声明后，可以自由复用和修改模板及美术资源。
