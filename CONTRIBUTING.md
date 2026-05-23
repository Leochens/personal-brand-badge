# Contributing

Issues and pull requests are welcome.

Please keep changes focused on the GuanTou Lab badge workflow:

- Preserve the `SKILL.md` frontmatter format.
- Keep the canonical badge target as `https://world.guantou.site/` unless the brand site changes.
- Keep generated snippets accessible and safe for external links.
- Update both `README.md` and `README.zh-CN.md` when public-facing behavior changes.

Before opening a PR, run:

```bash
python3 scripts/badge_snippet.py --format markdown
python3 scripts/badge_snippet.py --format react
```
