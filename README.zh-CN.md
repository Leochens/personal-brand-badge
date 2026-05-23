# Personal Brand Badge

[English README](README.md)

[![罐头实验室](https://world.guantou.site/badge.svg?theme=dark&accent=red&lang=zh&size=sm)](https://world.guantou.site/)

![Personal Brand Badge 介绍图](assets/cover.svg)

这是一个用于添加 GuanTou Lab 个人品牌徽章的 Codex skill。它会帮助 agent 在 README、文档、网站、应用、落地页、页脚、页头、关于页面、侧边栏、包页面和项目模板中放置带链接的品牌徽章。

## 它适合做什么

- 在不同仓库和网站中保持 GuanTou Lab badge 的一致展示。
- 生成 Markdown、HTML、响应式 `<picture>` 和 React 代码片段。
- 选择主题、强调色、语言和尺寸。
- 在不破坏原有设计/文档结构的前提下，选择低风险插入位置。

## 安装

```bash
git clone https://github.com/Leochens/skill-personal-brand-badge.git ~/.codex/skills/personal-brand-badge
```

然后可以这样告诉 Codex：

```text
Use $personal-brand-badge to add my portfolio badge to this project.
```

## 使用方式

生成 Markdown badge：

```bash
python3 scripts/badge_snippet.py --format markdown --theme dark --accent red --lang zh --size sm
```

生成 React 片段：

```bash
python3 scripts/badge_snippet.py --format react --theme dark --accent red --lang zh --size sm
```

标准跳转地址：

```text
https://world.guantou.site/
```

标准 badge endpoint：

```text
https://world.guantou.site/badge.svg
```

## 仓库结构

```text
SKILL.md                  Skill 指令
agents/openai.yaml        Codex UI 元数据
scripts/badge_snippet.py  Badge 代码片段生成器
```

## 了解更多罐头实验室项目

这个 skill 是 GuanTou Lab 个人 agent 工作流工具箱的一部分。可以访问 [罐头的世界](https://world.guantou.site/) 查看更多项目和产品。

## 开源协议

MIT License。见 [LICENSE](LICENSE)。
