# Digital Macalline Hero Visual

数字美凯龙长图主视觉 Codex skill。按每期主题生成一张年轻、干净的 3D 无字主视觉。

## 画面规则

- 输出 PNG：828×1640px。
- 顶部 600px 留给后续主标题和副标题，保持为安静的浅色背景。
- 中心主体居中，约从画面顶部 600px 处开始；底部淡入浅色背景，便于衔接正文模块。
- 人物、道具、场景和浅色主调随每期主题变化；背景纹理轻淡。
- 不出现标题、正文、数字、logo 或水印；气泡和 UI 卡片保持空白。

## 文件

- `SKILL.md`：触发条件和完整视觉工作流程。
- `agents/openai.yaml`：Codex 中显示的技能名称和默认调用提示。
- `scripts/compose_hero.py`：将竖版生成图整理到 828×1640 画布并衔接浅色底部。
- `requirements.txt`：画布脚本的 Python 依赖。

## 安装到个人 Codex skills 目录

将整个 `digital-macalline-hero-visual` 文件夹放入 `~/.codex/skills/`。目录结构应保持为：

```text
~/.codex/skills/digital-macalline-hero-visual/SKILL.md
~/.codex/skills/digital-macalline-hero-visual/agents/openai.yaml
~/.codex/skills/digital-macalline-hero-visual/scripts/compose_hero.py
```

## 使用画布脚本

先安装依赖：

```bash
python3 -m pip install -r requirements.txt
```

再将 `source.png` 替换为竖版生成图，`--scene-y` 按主体在源图中的位置调整：

```bash
python3 scripts/compose_hero.py source.png output.png --scene-y 265
```
