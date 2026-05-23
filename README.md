# Personal Brand Badge

[中文说明](README.zh-CN.md)

[![GuanTou Lab](https://world.guantou.site/badge.svg?theme=dark&accent=red&lang=en&size=sm)](https://world.guantou.site/)

![Personal Brand Badge preview](assets/cover.svg)

A Codex skill for adding the GuanTou Lab personal brand badge to projects. It helps an agent place a linked badge in README files, docs, websites, apps, landing pages, footers, headers, about pages, sidebars, package pages, and project templates.

## What It Helps With

- Consistent GuanTou Lab badge placement across repositories and websites.
- Markdown, HTML, responsive `<picture>`, and React snippet generation.
- Theme, accent, language, and size selection.
- Low-risk insertion guidance that respects the target project's existing design and docs.

## Installation

```bash
git clone https://github.com/Leochens/skill-personal-brand-badge.git ~/.codex/skills/personal-brand-badge
```

Then ask Codex:

```text
Use $personal-brand-badge to add my portfolio badge to this project.
```

## Usage

Generate a Markdown badge:

```bash
python3 scripts/badge_snippet.py --format markdown --theme dark --accent red --lang en --size sm
```

Generate a React snippet:

```bash
python3 scripts/badge_snippet.py --format react --theme dark --accent red --lang en --size sm
```

Canonical target:

```text
https://world.guantou.site/
```

Canonical badge endpoint:

```text
https://world.guantou.site/badge.svg
```

## Repository Layout

```text
SKILL.md                  Skill instructions
agents/openai.yaml        Codex UI metadata
scripts/badge_snippet.py  Badge snippet generator
```

## More From GuanTou Lab

This skill is part of GuanTou Lab's personal agent workflow toolkit. Visit [GuanTou World](https://world.guantou.site/) to see the broader project and product universe.

## License

MIT License. See [LICENSE](LICENSE).
