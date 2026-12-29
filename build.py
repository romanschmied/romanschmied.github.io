#!/usr/bin/env python3
"""Minimal static site generator for romanschmied.github.io and /foresight/."""

from __future__ import annotations

import argparse
import html
import re
import shutil
from datetime import date, datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from typing import Any

import yaml
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent
POSTS_DIR = ROOT / "foresight" / "posts"
DRAFTS_DIR = ROOT / "foresight" / "drafts"
STATIC_DIR = ROOT / "static"
TEMPLATES_DIR = ROOT / "templates"
OUT_DIR = ROOT / "_site"

MD = MarkdownIt("commonmark", {"html": True, "typographer": True}).enable(["table", "strikethrough"])

MATH_BLOCK_RE = re.compile(r"(\$\$[\s\S]+?\$\$)")
MATH_INLINE_RE = re.compile(r"(?<!\\)\$(?!\s)([^\$\n]+?)(?<!\s)\$")
FENCED_CODE_RE = re.compile(r"(```[\s\S]*?```|`[^`\n]+`)")


def render_markdown(text: str) -> str:
    """Render Markdown to HTML while shielding code spans and LaTeX math from mangling."""
    tokens: list[str] = []

    def stash(match: re.Match[str]) -> str:
        idx = len(tokens)
        tokens.append(match.group(0))
        return f"@@STASH_{idx}@@"

    # Protect code spans first so dollar signs inside code are untouched
    protected = FENCED_CODE_RE.sub(stash, text)
    protected = MATH_BLOCK_RE.sub(stash, protected)
    protected = MATH_INLINE_RE.sub(stash, protected)

    rendered = MD.render(protected)

    for idx, original in enumerate(tokens):
        placeholder = f"@@STASH_{idx}@@"
        if original.startswith("`"):
            # Render stashed code blocks/spans through MarkdownIt directly
            code_html = MD.renderInline(original) if not original.startswith("```") else MD.render(original)
            rendered = rendered.replace(f"<p>{placeholder}</p>", code_html)
            rendered = rendered.replace(placeholder, code_html)
        else:
            escaped = html.escape(original, quote=False)
            rendered = rendered.replace(placeholder, escaped)
    return rendered


def parse_post(post_dir: Path) -> dict[str, Any]:
    raw = (post_dir / "index.md").read_text(encoding="utf-8")
    if not raw.startswith("---\n"):
        raise ValueError(f"Missing YAML frontmatter in {post_dir / 'index.md'}")
    _, fm_text, body = raw.split("---\n", 2)
    meta = yaml.safe_load(fm_text) or {}

    post_date = meta["date"]
    if isinstance(post_date, str):
        post_date = date.fromisoformat(post_date)

    # Split optional appendix separated by '<!-- appendix -->'
    appendix_md = ""
    if "<!-- appendix -->" in body:
        body, appendix_md = body.split("<!-- appendix -->", 1)

    slug = meta.get("slug") or re.sub(r"^\d+-", "", post_dir.name)
    body_html = render_markdown(body.strip())
    appendix_html = render_markdown(appendix_md.strip()) if appendix_md.strip() else ""

    word_count = len(re.findall(r"\w+", body))
    reading_min = max(1, round(word_count / 230))

    return {
        "dir": post_dir,
        "number": int(meta["number"]),
        "slug": slug,
        "title": meta["title"],
        "date": post_date,
        "date_iso": post_date.isoformat(),
        "date_human": post_date.strftime("%B %-d, %Y"),
        "summary": meta.get("summary", "").strip(),
        "cover": meta.get("cover", ""),
        "cover_caption": meta.get("cover_caption", "").strip(),
        "cover_alt": meta.get("cover_alt", meta["title"]),
        "tags": meta.get("tags", []),
        "linkedin_url": meta.get("linkedin_url", "").strip(),
        "math": bool(meta.get("math", False)),
        "draft": bool(meta.get("draft", False)),
        "body_html": body_html,
        "appendix_html": appendix_html,
        "reading_min": reading_min,
        "url_path": f"/foresight/{slug}/",
    }


def fill_template(name: str, context: dict[str, str]) -> str:
    tpl = (TEMPLATES_DIR / name).read_text(encoding="utf-8")
    for key, val in context.items():
        tpl = tpl.replace(f"{{{{{key}}}}}", val)
    return tpl


def katex_head_tags(enabled: bool) -> str:
    if not enabled:
        return ""
    return (
        '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">\n'
        '  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>\n'
        '  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous"'
        """ onload="renderMathInElement(document.body,{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false});"></script>"""
    )


def build_rss(site: dict[str, Any], posts: list[dict[str, Any]]) -> str:
    base = site["site_url"].rstrip("/")
    nl = site["newsletter"]
    items = []
    for p in reversed(posts):
        link = f"{base}{p['url_path']}"
        pub = format_datetime(datetime(p["date"].year, p["date"].month, p["date"].day, 10, 0, tzinfo=timezone.utc))
        desc = html.escape(p["summary"])
        items.append(
            f"    <item>\n"
            f"      <title>{html.escape(p['title'])}</title>\n"
            f"      <link>{link}</link>\n"
            f"      <guid isPermaLink=\"true\">{link}</guid>\n"
            f"      <pubDate>{pub}</pubDate>\n"
            f"      <description>{desc}</description>\n"
            f"    </item>"
        )
    now_rfc = format_datetime(datetime.now(timezone.utc))
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        "  <channel>\n"
        f"    <title>{html.escape(nl['title'])}</title>\n"
        f"    <link>{base}/foresight/</link>\n"
        f"    <atom:link href=\"{base}/foresight/rss.xml\" rel=\"self\" type=\"application/rss+xml\"/>\n"
        f"    <description>{html.escape(nl['subtitle'])}</description>\n"
        "    <language>en</language>\n"
        f"    <lastBuildDate>{now_rfc}</lastBuildDate>\n"
        + "\n".join(items)
        + "\n  </channel>\n</rss>\n"
    )


def build_sitemap(site: dict[str, Any], posts: list[dict[str, Any]]) -> str:
    base = site["site_url"].rstrip("/")
    urls = [f"{base}/", f"{base}/foresight/"] + [f"{base}{p['url_path']}" for p in posts]
    entries = "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{entries}\n"
        "</urlset>\n"
    )


def build(include_drafts: bool = False) -> None:
    site = yaml.safe_load((ROOT / "site.yml").read_text(encoding="utf-8"))
    base_url = site["site_url"].rstrip("/")
    nl = site["newsletter"]
    author = site["author"]

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True)

    # Copy static assets directly to output root
    for item in STATIC_DIR.iterdir():
        dest = OUT_DIR / item.name
        if item.is_dir():
            shutil.copytree(item, dest)
        else:
            shutil.copy2(item, dest)

    # Load and sort posts chronologically by issue number
    post_dirs = [d for d in sorted(POSTS_DIR.iterdir()) if d.is_dir() and (d / "index.md").exists()]
    if include_drafts and DRAFTS_DIR.exists():
        post_dirs += [d for d in sorted(DRAFTS_DIR.iterdir()) if d.is_dir() and (d / "index.md").exists()]
    posts = [parse_post(d) for d in post_dirs]
    if not include_drafts:
        posts = [p for p in posts if not p["draft"]]
    posts.sort(key=lambda p: p["number"])

    # --- Render individual post pages ---
    for i, post in enumerate(posts):
        post_out = OUT_DIR / "foresight" / post["slug"]
        post_out.mkdir(parents=True, exist_ok=True)

        # Copy co-located assets (covers, diagrams)
        for asset in post["dir"].iterdir():
            if asset.name != "index.md" and asset.is_file():
                shutil.copy2(asset, post_out / asset.name)

        cover_html = ""
        og_image = f"{base_url}/og-default.png"
        if post["cover"]:
            og_image = f"{base_url}{post['url_path']}{post['cover']}"
            cap = f"<figcaption>{html.escape(post['cover_caption'])}</figcaption>" if post["cover_caption"] else ""
            cover_html = (
                f'<figure class="post-cover">'
                f'<img src="{html.escape(post["cover"])}" alt="{html.escape(post["cover_alt"])}" loading="eager">'
                f"{cap}</figure>"
            )

        appendix_block = ""
        if post["appendix_html"]:
            appendix_block = (
                '<aside class="math-appendix" id="appendix">\n'
                f"{post['appendix_html']}\n"
                "</aside>"
            )

        linkedin_block = ""
        if post["linkedin_url"]:
            linkedin_block = (
                f'<a class="pill-link" href="{html.escape(post["linkedin_url"])}" '
                f'target="_blank" rel="noopener">Discuss on LinkedIn &rarr;</a>'
            )

        prev_html = '<span class="nav-empty"></span>'
        if i > 0:
            prev_p = posts[i - 1]
            prev_html = (
                f'<a class="post-nav-link prev" href="{prev_p["url_path"]}">'
                f'<span class="nav-label">&larr; Previous (#{prev_p["number"]})</span>'
                f'<span class="nav-title">{html.escape(prev_p["title"])}</span></a>'
            )

        next_html = '<span class="nav-empty"></span>'
        if i + 1 < len(posts):
            next_p = posts[i + 1]
            next_html = (
                f'<a class="post-nav-link next" href="{next_p["url_path"]}">'
                f'<span class="nav-label">Next (#{next_p["number"]}) &rarr;</span>'
                f'<span class="nav-title">{html.escape(next_p["title"])}</span></a>'
            )

        draft_badge = ' <span class="draft-badge">Draft</span>' if post["draft"] else ""
        tags_html = " ".join(f'<span class="tag">#{html.escape(t)}</span>' for t in post["tags"])

        article_html = fill_template("post.html", {
            "ISSUE_NUM": str(post["number"]),
            "DRAFT_BADGE": draft_badge,
            "POST_TITLE": html.escape(post["title"]),
            "DATE_ISO": post["date_iso"],
            "DATE_HUMAN": post["date_human"],
            "READING_MIN": str(post["reading_min"]),
            "COVER_HTML": cover_html,
            "BODY_HTML": post["body_html"],
            "APPENDIX_HTML": appendix_block,
            "TAGS_HTML": tags_html,
            "LINKEDIN_LINK": linkedin_block,
            "PREV_LINK": prev_html,
            "NEXT_LINK": next_html,
        })

        full_html = fill_template("base.html", {
            "PAGE_TITLE": f"{html.escape(post['title'])} — {html.escape(nl['title'])}",
            "META_DESCRIPTION": html.escape(post["summary"] or nl["subtitle"]),
            "CANONICAL_URL": f"{base_url}{post['url_path']}",
            "OG_TYPE": "article",
            "OG_IMAGE": og_image,
            "EXTRA_HEAD": katex_head_tags(post["math"]),
            "HEADER_NAV": (
                '<a class="brand-link" href="/foresight/">'
                '<img class="brand-logo logo-light" src="/logo-titled-light.svg" alt="Foresight from the Backend">'
                '<img class="brand-logo logo-dark" src="/logo-titled-dark.svg" alt="Foresight from the Backend">'
                '</a>'
                '<nav class="top-nav">'
                '<a href="/foresight/">Archive</a>'
                '<a href="/foresight/rss.xml">RSS</a>'
                '<a href="/">Roman Schmied</a>'
                '</nav>'
            ),
            "MAIN_CONTENT": article_html,
            "AUTHOR_NAME": html.escape(author["name"]),
            "YEAR": str(date.today().year),
        })
        (post_out / "index.html").write_text(full_html, encoding="utf-8")

    # --- Render /foresight/ archive page (newest first) ---
    cards = []
    for post in reversed(posts):
        thumb = ""
        if post["cover"]:
            thumb = (
                f'<a class="card-thumb" href="{post["url_path"]}">'
                f'<img src="{post["url_path"]}{html.escape(post["cover"])}" '
                f'alt="{html.escape(post["cover_alt"])}" loading="lazy"></a>'
            )
        draft_badge = ' <span class="draft-badge">Draft</span>' if post["draft"] else ""
        cards.append(
            f'<article class="post-card">\n'
            f'  {thumb}\n'
            f'  <div class="card-body">\n'
            f'    <div class="card-meta">#{post["number"]} &middot; '
            f'<time datetime="{post["date_iso"]}">{post["date_human"]}</time> &middot; '
            f'{post["reading_min"]} min read{draft_badge}</div>\n'
            f'    <h2><a href="{post["url_path"]}">{html.escape(post["title"])}</a></h2>\n'
            f'    <p>{html.escape(post["summary"])}</p>\n'
            f'  </div>\n'
            f'</article>'
        )

    archive_body = fill_template("foresight_index.html", {
        "NL_TITLE": html.escape(nl["title"]),
        "NL_SUBTITLE": html.escape(nl["subtitle"]),
        "POST_COUNT": str(len(posts)),
        "LINKEDIN_NEWSLETTER": html.escape(author["linkedin_newsletter"]),
        "POST_CARDS": "\n".join(cards),
    })

    archive_html = fill_template("base.html", {
        "PAGE_TITLE": f"{html.escape(nl['title'])} — {html.escape(author['name'])}",
        "META_DESCRIPTION": html.escape(nl["subtitle"]),
        "CANONICAL_URL": f"{base_url}/foresight/",
        "OG_TYPE": "website",
        "OG_IMAGE": f"{base_url}/og-default.png",
        "EXTRA_HEAD": "",
        "HEADER_NAV": (
            '<a class="brand-link" href="/foresight/">'
            '<img class="brand-logo logo-light" src="/logo-titled-light.svg" alt="Foresight from the Backend">'
            '<img class="brand-logo logo-dark" src="/logo-titled-dark.svg" alt="Foresight from the Backend">'
            '</a>'
            '<nav class="top-nav">'
            '<a href="/foresight/rss.xml">RSS</a>'
            '<a href="/">Roman Schmied</a>'
            '</nav>'
        ),
        "MAIN_CONTENT": archive_body,
        "AUTHOR_NAME": html.escape(author["name"]),
        "YEAR": str(date.today().year),
    })
    (OUT_DIR / "foresight" / "index.html").write_text(archive_html, encoding="utf-8")

    # --- Render root hub page / ---
    latest = posts[-3:][::-1]
    latest_items = "\n".join(
        f'<li><span class="mini-num">#{p["number"]}</span> '
        f'<a href="{p["url_path"]}">{html.escape(p["title"])}</a> '
        f'<time datetime="{p["date_iso"]}">{p["date_human"]}</time></li>'
        for p in latest
    )
    repo_items = "\n".join(
        f'<li><a href="{html.escape(proj["url"])}" target="_blank" rel="noopener">'
        f'<strong>{html.escape(proj["name"])}</strong></a> &mdash; '
        f'{html.escape(proj["description"])}</li>'
        for proj in site.get("projects", [])
    )

    home_body = fill_template("home.html", {
        "AUTHOR_NAME": html.escape(author["name"]),
        "AUTHOR_TAGLINE": html.escape(author["tagline"]),
        "AUTHOR_BIO": html.escape(author["bio"]),
        "NL_TITLE": html.escape(nl["title"]),
        "NL_SUBTITLE": html.escape(nl["subtitle"]),
        "LATEST_POSTS": latest_items,
        "REPO_ITEMS": repo_items,
        "GITHUB_URL": html.escape(author["github"]),
    })

    home_html = fill_template("base.html", {
        "PAGE_TITLE": html.escape(author["name"]),
        "META_DESCRIPTION": html.escape(author["bio"]),
        "CANONICAL_URL": f"{base_url}/",
        "OG_TYPE": "website",
        "OG_IMAGE": f"{base_url}/og-default.png",
        "EXTRA_HEAD": "",
        "HEADER_NAV": (
            f'<a class="site-wordmark" href="/">{html.escape(author["name"])}</a>'
            '<nav class="top-nav">'
            '<a href="/foresight/">Newsletter</a>'
            f'<a href="{html.escape(author["github"])}" target="_blank" rel="noopener">GitHub</a>'
            f'<a href="{html.escape(author["linkedin"])}" target="_blank" rel="noopener">LinkedIn</a>'
            '</nav>'
        ),
        "MAIN_CONTENT": home_body,
        "AUTHOR_NAME": html.escape(author["name"]),
        "YEAR": str(date.today().year),
    })
    (OUT_DIR / "index.html").write_text(home_html, encoding="utf-8")

    # RSS and sitemap
    (OUT_DIR / "foresight" / "rss.xml").write_text(build_rss(site, posts), encoding="utf-8")
    (OUT_DIR / "sitemap.xml").write_text(build_sitemap(site, posts), encoding="utf-8")
    print(f"Built {len(posts)} post(s) into {OUT_DIR}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--drafts", action="store_true", help="Include draft posts in build")
    args = parser.parse_args()
    build(include_drafts=args.drafts)
