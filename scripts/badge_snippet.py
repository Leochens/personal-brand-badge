#!/usr/bin/env python3
"""Generate GuanTou Lab badge URLs and embed snippets."""

from __future__ import annotations

import argparse
from html import escape
from urllib.parse import urlencode


BADGE_ENDPOINT = "https://world.guantou.site/badge.svg"
TARGET_URL = "https://world.guantou.site/"
DEFAULT_ALT = "GuanTou Lab"

SIZE_DIMENSIONS = {
    "sm": (220, 52),
    "md": (264, 62),
    "lg": (330, 78),
}


def badge_url(theme: str, accent: str, lang: str, size: str) -> str:
    return f"{BADGE_ENDPOINT}?{urlencode({'theme': theme, 'accent': accent, 'lang': lang, 'size': size})}"


def dimensions(size: str) -> tuple[int, int]:
    return SIZE_DIMENSIONS.get(size, SIZE_DIMENSIONS["sm"])


def jsx_attr(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def markdown(url: str, target: str, alt: str) -> str:
    return f"[![{alt}]({url})]({target})"


def html(url: str, target: str, alt: str, size: str, click_handler: str | None = None) -> str:
    width, height = dimensions(size)
    click_attr = f' onclick="{escape(click_handler, quote=True)}"' if click_handler else ""
    return (
        f'<a href="{escape(target)}" target="_blank" rel="noreferrer" '
        f'aria-label="Visit {escape(alt)} portfolio"{click_attr}>\n'
        f'  <img src="{escape(url)}" alt="{escape(alt)}" width="{width}" height="{height}" />\n'
        f"</a>"
    )


def picture(
    theme: str,
    accent: str,
    lang: str,
    size: str,
    target: str,
    alt: str,
    click_handler: str | None = None,
) -> str:
    dark_url = badge_url("dark", accent, lang, size)
    light_url = badge_url("light", accent, lang, size)
    width, height = dimensions(size)
    click_attr = f' onclick="{escape(click_handler, quote=True)}"' if click_handler else ""
    return (
        f'<a href="{escape(target)}" target="_blank" rel="noreferrer" '
        f'aria-label="Visit {escape(alt)} portfolio"{click_attr}>\n'
        "  <picture>\n"
        f'    <source media="(prefers-color-scheme: dark)" srcset="{escape(dark_url)}" />\n'
        f'    <img src="{escape(light_url)}" alt="{escape(alt)}" width="{width}" height="{height}" />\n'
        "  </picture>\n"
        f"</a>"
    )


def react(url: str, target: str, alt: str, size: str, click_handler: str | None = None) -> str:
    width, height = dimensions(size)
    click_attr = f" onClick={{() => {click_handler}}}" if click_handler else ""
    return (
        f'<a href="{jsx_attr(target)}" target="_blank" rel="noreferrer" '
        f'aria-label="Visit {jsx_attr(alt)} portfolio"{click_attr}>\n'
        f'  <img src="{jsx_attr(url)}" alt="{jsx_attr(alt)}" width="{width}" height="{height}" />\n'
        f"</a>"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate GuanTou Lab badge snippets.")
    parser.add_argument("--format", choices=["url", "markdown", "html", "picture", "react"], default="markdown")
    parser.add_argument("--theme", default="dark")
    parser.add_argument("--accent", default="red")
    parser.add_argument("--lang", default="en")
    parser.add_argument("--size", default="sm")
    parser.add_argument("--target", default=TARGET_URL)
    parser.add_argument("--alt", default=DEFAULT_ALT)
    parser.add_argument(
        "--click-handler",
        default=None,
        help="Optional JS expression for HTML onclick or React onClick, e.g. trackPortfolioBadgeClick()",
    )
    args = parser.parse_args()

    url = badge_url(args.theme, args.accent, args.lang, args.size)
    if args.format == "url":
        print(url)
    elif args.format == "markdown":
        print(markdown(url, args.target, args.alt))
    elif args.format == "picture":
        print(picture(args.theme, args.accent, args.lang, args.size, args.target, args.alt, args.click_handler))
    elif args.format == "react":
        print(react(url, args.target, args.alt, args.size, args.click_handler))
    else:
        print(html(url, args.target, args.alt, args.size, args.click_handler))


if __name__ == "__main__":
    main()
