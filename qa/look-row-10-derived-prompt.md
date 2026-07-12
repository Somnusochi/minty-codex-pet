# Minty V2 注视行视觉与比例规范

## 反推依据

项目没有保留最初的文字提示词，因此本规范直接从以下已确认成品反推，并作为后续修复的唯一视觉约束：

- 第 0、3、6 行的站立帧：确定 Minty 的大头、宽发量、紧凑短身和常规画面占比。
- `qa/source-strips/look-row-10-hd-reference.png`：恢复的原高清第十行，确定注视动画的画风、下半身、袜鞋和左半圈方向。
- `qa/source-strips/look-row-9-right-final.png`：用户确认动作与画面完整性的 v32 第九行，确定右半圈方向和八帧动作内容。

第十行没有重新生成。最终第九行也没有混入后续错误重绘帧，而是在完整 v32 八帧上统一校准比例；禁止单帧替换、脸部拼贴或头部拼贴。

## 统一角色规范

| 部位 | 权威描述 | 禁止项 |
| --- | --- | --- |
| 画风 | 最终 `192×208` 直接阅读的柔和 2D 日系游戏精灵；略带水彩感和低分辨率像素过渡，薄荷、奶白、深青绿色低对比配色 | 高清动漫立绘重解释、矢量硬边、硬黑描边、塑料高光、过度锐化 |
| 比例 | super-deformed chibi；大头、宽发量、短而紧凑的身体，头部约占可见高度一半 | 修长身体、小头、逐帧缩小、为表达方向而整体倾斜 |
| 头发与饰品 | 浅薄荷绿波浪长发、奶油白高光、淡青蓝/薰衣草紫发尾；观察者左侧固定青绿色六瓣旋涡花饰和深青蝴蝶结 | 花饰翻面、发量忽大忽小、第二张脸或第二颗头 |
| 服装 | 白色露肩短裙、深青胸衣和腰带、胸前白色花瓣、腰部圆形花饰、宽松白袖和深青袖口、短 A 字百褶裙 | 改款、道具、文字、标签、特效 |
| 腿部 | 裙摆下只露一小段暖桃色皮肤；双腿短、直、靠近，膝踝轴线保持正面 | 长裸腿、迈步、交叉、屈膝、外摆、粗细突变 |
| 白色筒袜 | 短而紧凑的柔和象牙白筒袜，轮廓圆润、有轻微软垫感和脚踝收束；带暖黄与淡桃色水彩阴影、薄荷灰软边 | 把袜子删成裸腿、薄丝袜、极矮袜口、长袜靴、蓬松袜套 |
| 鞋 | 扁、宽、低的深青绿色圆头鞋，鞋面为柔和栅格化的浅色交叉带；两鞋靠近并正向 | 高帮、窄长、厚底、普通玛丽珍鞋、鞋距或鞋底基线跳变 |

## 注视动作机制

- 眼睛先移动，头部围绕固定颈点做克制的俯仰与左右转动；刘海和内层发丝随头部变化。
- 肩膀、躯干、腰带中心、裙摆中心、双腿、白色筒袜、鞋距和鞋底基线保持稳定。
- 下半身基本不动，裙摆和后方缎带只允许极轻微变化。
- `090°` 必须明确看向屏幕右侧，`270°` 必须明确看向屏幕左侧；屏幕方向永远以观察者坐标为准。
- `157.5°` 因低头和 3/4 视角允许轮廓自然变矮，但不能出现整个人缩放；`337.5° → 000°` 两个抬头帧必须近似等体量。

## 正式轮廓与连续性

| 方向 | 000 | 022.5 | 045 | 067.5 | 090 | 112.5 | 135 | 157.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 第九行包围框 | 128×196 | 124×198 | 120×200 | 118×199 | 118×198 | 118×196 | 117×195 | 117×189 |

| 方向 | 180 | 202.5 | 225 | 247.5 | 270 | 292.5 | 315 | 337.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 第十行包围框 | 128×197 | 123×197 | 120×197 | 120×197 | 111×197 | 125×197 | 124×197 | 125×199 |

正式第九行中位高度为 `197px`、中位可见像素约 `17594`；第十行为 `197px`、约 `17722`。`337.5° → 000°` 面积比为 `1.005`，已消除抬头边界的缩小跳变；`157.5° → 180°` 面积比为 `1.089`，保留低头 3/4 姿态的自然轮廓差异。

## 未来整行重绘提示词

```text
Use case: precise-object-edit
Asset type: one coherent eight-frame Codex v2 look row

Use the accepted complete row only for its eight ordered gaze actions. Use the recovered HD row 10 and approved standing rows for Minty's native rendering, large-head compact-body proportions, canvas occupancy, dress width, lower-body anatomy, short ivory-white tube socks, and broad low crossed-strap shoes.

Generate exactly eight complete full-body sprites as one coherent family. Keep the torso and lower body frontal and grounded. Eyes lead; the head and neck follow with restrained yaw/pitch. Waist center, skirt center, leg axes, tube socks, shoe midpoint, and sole baseline remain fixed. The skirt and ribbon tails move only microscopically.

Preserve a stable outer head/hair volume. Looking down changes the face, eyes, eyelids, chin, and inner hair overlap; it must not make the complete character progressively shrink. Keep pitch-matched poses within roughly 5% of the accepted reference's height and filled area. Never repair one frame independently.

Character lock: pale mint waist-length wavy hair, cream highlights, restrained cyan/lavender tips, teal six-lobed swirl flower and bow fixed on viewer-left, teal-gradient eyes, white off-shoulder dress, deep-teal bodice and belt, white petal chest, circular waist ornament, short pleated skirt, compact ivory-white tube socks, low broad dark-teal rounded shoes with pale crossed straps.

Style: softly downsampled watercolor-like Japanese game sprite at 192×208 per final cell; muted mint/cream/deep-teal palette; no vector hard edges or glossy modern anime restyle.

Backdrop: perfectly flat #ff00ff chroma key. No gradient, shadow, floor, reflection, scenery, text, labels, grids, effects, watermark, duplicate face, second head, flipped ornament, missing socks, lower-body motion, or scale drift.
```

## 验收重点

- 两行连播时不能出现画风、像素密度、头身比或角色体积切换。
- 第九行八帧鞋中心误差不超过 `0.5px`，鞋底统一到 `y=203`。
- 前 9 行必须与原正式图集逐像素一致。
- `qa/validation-v2.json` 必须 `ok: true`；透明像素不得残留非零 RGB。
- 后续候选只要出现错脸、重复头部、错误方向、袜鞋变形或新画面错误，整行判废，不得局部拼回正式图集。
