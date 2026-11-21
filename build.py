#!/usr/bin/env python3
"""
build.py — Zero-Dependency Static Site Generator for Jess Keeler's Portfolio
Compiles `.md` and `.html` source files in `src/` using `template.html` into
100% static, Lynx-compatible HTML files in the site root.
- Dynamically builds the visual art gallery on `lab.html` from `assets/art/`
- Dynamically builds the chronological blog index on `blog.html` from `src/blog/*.md`

Usage:
  python3 build.py                          # Build once
  python3 build.py --watch                  # Auto-rebuild on changes
  python3 build.py --new-post "Post Title"  # Create a new timestamped blog post in src/blog/
"""
from datetime import datetime
import html
import os
import re
import sys
import time
from pathlib import Path

TEMPLATE_FILE = "template.html"
SRC_DIR = "src"
OUT_DIR = "."
ART_DIR = Path("assets/art")
BLOG_SRC_DIR = Path("src/blog")
DEFAULT_BLOG_IMAGE = "assets/blog/crt-terminal-post.svg"
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "post"


def parse_frontmatter(raw_text):
    """Parses simple YAML-like --- frontmatter at the top of a file."""
    meta = {"title": "Portfolio", "nav": "home"}
    if raw_text.startswith("---"):
        parts = raw_text.split("---", 2)
        if len(parts) >= 3:
            fm_lines = parts[1].strip().splitlines()
            for line in fm_lines:
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip().lower()] = v.strip()
            return meta, parts[2].strip()
    return meta, raw_text.strip()


def humanize_stem(stem: str):
    clean = re.sub(r"^\d+[-_]+", "", stem)
    if "__" in clean:
        tag_part, title_part = clean.split("__", 1)
        tag = re.sub(r"[-_]+", " ", tag_part).strip().upper() or "VISUAL ART"
        title = re.sub(r"[-_]+", " ", title_part).strip().title() or "Untitled"
    else:
        tag = "VISUAL ART"
        title = re.sub(r"[-_]+", " ", clean).strip().title() or "Untitled"
    return tag, title


def build_art_gallery() -> str:
    if not ART_DIR.exists():
        return "            <p>No artwork files found in <code>assets/art/</code>.</p>"

    image_files = sorted(
        f for f in ART_DIR.iterdir()
        if f.is_file() and f.suffix.lower() in IMAGE_EXTENSIONS
    )

    if not image_files:
        return "            <p>Drop images into <code>assets/art/</code> and run <code>python3 build.py</code> to populate this gallery.</p>"

    cards_html = []
    for img_path in image_files:
        default_tag, default_title = humanize_stem(img_path.stem)
        meta = {
            "title": default_title,
            "tag": default_tag,
            "desc": "",
            "alt": default_title,
        }

        sidecar = img_path.with_suffix(".txt")
        if sidecar.exists():
            for line in sidecar.read_text(encoding="utf-8").splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    k = k.strip().lower()
                    if k in meta:
                        meta[k] = v.strip()

        rel_src = img_path.as_posix()
        safe_title = html.escape(meta["title"])
        safe_tag = html.escape(meta["tag"])
        safe_desc = html.escape(meta["desc"])
        safe_alt = html.escape(meta["alt"] or meta["title"])

        desc_html = f'\n                <p class="gallery-desc">{safe_desc}</p>' if safe_desc else ""

        card = f"""            <figure class="gallery-item bevel-out">
              <div class="gallery-thumb">
                <a href="{rel_src}" target="_blank" title="View full size: {safe_title}" style="display:block; width:100%; height:100%;">
                  <img src="{rel_src}" alt="{safe_alt}" loading="lazy">
                </a>
              </div>
              <figcaption class="gallery-caption">
                <span class="gallery-tag">{safe_tag}</span>
                <h4 class="gallery-title">{safe_title}</h4>{desc_html}
              </figcaption>
            </figure>"""
        cards_html.append(card)

    return "\n\n".join(cards_html)


def extract_first_paragraph(md_body: str, max_chars: int = 200) -> str:
    for line in md_body.splitlines():
        s = line.strip()
        if not s or s.startswith(("#", ">", "-", "*", "|", "<", "!", "```", "[")):
            continue
        if re.match(r"^\d+\.", s):
            continue
        clean = re.sub(r"[*_`]", "", s)
        clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
        if len(clean) > 20:
            return clean[:max_chars].rsplit(" ", 1)[0] + "..." if len(clean) > max_chars else clean
    return "Dev log entry and technical notes."


def build_blog_cards() -> str:
    """
    Scans `src/blog/*.md`, parses frontmatter (`title`, `date`, `image`, `summary`, `tag`),
    sorts newest-first by `date` (or filename), and returns HTML `.blog-card` blocks for `blog.html`.
    """
    if not BLOG_SRC_DIR.exists():
        return "          <p>No blog posts found in <code>src/blog/</code>.</p>"

    md_files = list(BLOG_SRC_DIR.glob("*.md"))
    if not md_files:
        return "          <p>No blog posts yet. Run <code>python3 build.py --new-post \"Post Title\"</code> or drop a <code>.docx</code> into <code>blog_inbox/</code> and run <code>make blog-import</code>.</p>"

    posts = []
    for f in md_files:
        raw = f.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw)
        slug = f.stem
        title = meta.get("title", slug.replace("-", " ").title())
        date_str = meta.get("date", "")
        if not date_str:
            mtime = datetime.fromtimestamp(f.stat().st_mtime)
            date_str = mtime.strftime("%Y-%m-%d %H:%M")
        tag = meta.get("tag", "DEV LOG // TECH COMM")
        image = meta.get("image", DEFAULT_BLOG_IMAGE)
        summary = meta.get("summary") or extract_first_paragraph(body)

        posts.append({
            "slug": slug,
            "title": title,
            "date": date_str,
            "tag": tag,
            "image": image,
            "summary": summary,
        })

    # Sort newest first by date string (YYYY-MM-DD HH:MM sorts lexicographically in descending order)
    posts.sort(key=lambda p: (p["date"], p["slug"]), reverse=True)

    cards = []
    for p in posts:
        safe_title = html.escape(p["title"])
        safe_date = html.escape(p["date"])
        safe_tag = html.escape(p["tag"])
        safe_summary = html.escape(p["summary"])
        safe_img = html.escape(p["image"])
        post_url = f'blog/{p["slug"]}.html'

        card = f"""          <article class="blog-card bevel-out">
            <div class="blog-card-thumb">
              <a href="{post_url}" style="display:block; width:100%; height:100%;">
                <img src="{safe_img}" alt="Cover image for {safe_title}" loading="lazy">
              </a>
            </div>
            <div class="blog-card-body">
              <div>
                <div class="blog-card-header">
                  <span class="sample-meta" style="margin:0;">{safe_tag}</span>
                  <time class="blog-date">&#128197; {safe_date}</time>
                </div>
                <h3 class="blog-title"><a href="{post_url}" style="text-decoration:none;">{safe_title}</a></h3>
                <p class="blog-desc">{safe_summary}</p>
              </div>
              <div>
                <a href="{post_url}" class="btn-link">Open Blog Post &rarr;</a>
              </div>
            </div>
          </article>"""
        cards.append(card)

    return "\n\n".join(cards)


def simple_markdown_to_html(md_text):
    code_blocks = []

    def save_code_block(match):
        code_content = match.group(2).strip("\n")
        code_content = (
            code_content.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )
        code_blocks.append(f'<pre class="code-block">{code_content}</pre>')
        return f"@@CODEBLOCK_{len(code_blocks) - 1}@@"

    md_text = re.sub(r"```(\w*)\n(.*?)```", save_code_block, md_text, flags=re.DOTALL)

    def format_inline(text):
        text = re.sub(
            r"!\[([^\]]*)\]\(([^)]+)\)",
            r'<img src="\2" alt="\1" style="max-width:100%; height:auto; border:2px solid var(--border-light); margin:8px 0;">',
            text,
        )
        text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
        text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
        text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
        text = re.sub(
            r"\[([^\]]+)\]\(([^)]+)\)\{\.btn-link\}",
            r'<a href="\2" class="btn-link">\1</a>',
            text,
        )
        text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
        return text

    lines = md_text.splitlines()
    html_out = []
    in_ul = False
    in_ol = False
    in_table = False

    def close_blocks():
        nonlocal in_ul, in_ol, in_table
        if in_ul:
            html_out.append("</ul>")
            in_ul = False
        if in_ol:
            html_out.append("</ol>")
            in_ol = False
        if in_table:
            html_out.append("</tbody></table>")
            in_table = False

    for line in lines:
        stripped = line.strip()
        if not stripped:
            close_blocks()
            continue

        if stripped.startswith("@@CODEBLOCK_"):
            close_blocks()
            idx = int(stripped.replace("@@CODEBLOCK_", "").replace("@@", ""))
            html_out.append(code_blocks[idx])
            continue

        if stripped.startswith("<"):
            close_blocks()
            html_out.append(line)
            continue

        if stripped.startswith("|") and stripped.endswith("|"):
            if in_ul or in_ol:
                close_blocks()
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if all(re.match(r"^:?-{2,}:?$", c) for c in cells):
                continue
            if not in_table:
                html_out.append('<table class="bevel-out" style="width:100%; border-collapse:collapse; margin:12px 0; font-size:13px;">')
                html_out.append("<thead><tr>")
                for c in cells:
                    html_out.append(f'<th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left;">{format_inline(c)}</th>')
                html_out.append("</tr></thead><tbody>")
                in_table = True
            else:
                html_out.append("<tr>")
                for c in cells:
                    html_out.append(f'<td style="border:1px solid var(--border-dark); padding:6px 8px;">{format_inline(c)}</td>')
                html_out.append("</tr>")
            continue

        if stripped.startswith("> [!CAUTION]"):
            close_blocks()
            body = format_inline(stripped.replace("> [!CAUTION]", "").strip())
            html_out.append(f'<div class="admonition admonition-caution">{body}</div>')
            continue
        if stripped.startswith("> [!TIP]"):
            close_blocks()
            body = format_inline(stripped.replace("> [!TIP]", "").strip())
            html_out.append(f'<div class="admonition admonition-tip">{body}</div>')
            continue
        if stripped.startswith("> "):
            close_blocks()
            body = format_inline(stripped[2:].strip())
            html_out.append(f'<blockquote class="admonition">{body}</blockquote>')
            continue

        if stripped.startswith("#### "):
            close_blocks()
            html_out.append(f"<h4>{format_inline(stripped[5:])}</h4>")
            continue
        if stripped.startswith("### "):
            close_blocks()
            html_out.append(f"<h3>{format_inline(stripped[4:])}</h3>")
            continue
        if stripped.startswith("## "):
            close_blocks()
            html_out.append(f"<h2>{format_inline(stripped[3:])}</h2>")
            continue

        if stripped.startswith("- ") or stripped.startswith("* "):
            if in_ol or in_table:
                close_blocks()
            if not in_ul:
                html_out.append("<ul>")
                in_ul = True
            html_out.append(f"  <li>{format_inline(stripped[2:])}</li>")
            continue

        ol_match = re.match(r"^\d+\.\s+(.*)$", stripped)
        if ol_match:
            if in_ul or in_table:
                close_blocks()
            if not in_ol:
                html_out.append('<ol class="step-list">')
                in_ol = True
            html_out.append(f"  <li>{format_inline(ol_match.group(1))}</li>")
            continue

        close_blocks()
        html_out.append(f"<p>{format_inline(stripped)}</p>")

    close_blocks()
    return "\n".join("        " + l for l in html_out)


def wrap_blog_post_header(meta: dict, rendered_body: str, root_prefix: str) -> str:
    """If a Markdown file is inside `src/blog/`, automatically prepend the Back button, Title, Timestamp, and Hero Image."""
    title = html.escape(meta.get("title", "Blog Post"))
    date_str = html.escape(meta.get("date", "Undated"))
    tag = html.escape(meta.get("tag", "DEV LOG // TECH COMM"))
    img = meta.get("image", "")
    img_html = ""
    if img:
        resolved_img = img if img.startswith(("http", "../")) else f"{root_prefix}{img}"
        img_html = f'\n        <img src="{html.escape(resolved_img)}" alt="{title}" class="blog-hero-img">'

    header_block = f"""        <p style="margin-top:0;"><a href="{root_prefix}blog.html" class="btn-link">&larr; Back to Blog Index</a></p>
        <h2>// {title}</h2>
        <div class="blog-card-header" style="margin-bottom: 10px;">
          <span class="sample-meta" style="margin:0;">{tag}</span>
          <time class="blog-date">&#128197; Submitted: {date_str}</time>
        </div>{img_html}"""
    return header_block + "\n" + rendered_body


def build_site(quiet=False):
    with open(TEMPLATE_FILE, "r", encoding="utf-8") as f:
        template = f.read()

    art_gallery_html = build_art_gallery()
    blog_posts_html = build_blog_cards()

    built_files = []
    for root, _, files in os.walk(SRC_DIR):
        for file in sorted(files):
            if not (file.endswith(".md") or file.endswith(".html")):
                continue

            src_path = os.path.join(root, file)
            rel_dir = os.path.relpath(root, SRC_DIR)
            out_dir = OUT_DIR if rel_dir == "." else os.path.join(OUT_DIR, rel_dir)
            os.makedirs(out_dir, exist_ok=True)

            base_name = os.path.splitext(file)[0]
            out_path = os.path.join(out_dir, base_name + ".html")

            depth = 0 if rel_dir == "." else len(rel_dir.split(os.sep))
            root_prefix = "../" * depth

            with open(src_path, "r", encoding="utf-8") as f:
                raw = f.read()

            meta, body = parse_frontmatter(raw)
            if file.endswith(".md"):
                rendered_body = simple_markdown_to_html(body)
                if rel_dir == "blog" or meta.get("nav") == "blog":
                    rendered_body = wrap_blog_post_header(meta, rendered_body, root_prefix)
            else:
                rendered_body = body

            rendered_body = (
                rendered_body
                .replace("{{art_gallery}}", art_gallery_html)
                .replace("{{blog_posts}}", blog_posts_html)
            )

            nav = meta.get("nav", "home")
            page_html = (
                template.replace("{{title}}", meta.get("title", "Portfolio"))
                .replace("{{root_prefix}}", root_prefix)
                .replace("{{active_home}}", "active" if nav == "home" else "")
                .replace("{{active_blog}}", "active" if nav == "blog" else "")
                .replace("{{active_resume}}", "active" if nav == "resume" else "")
                .replace("{{active_samples}}", "active" if nav == "samples" else "")
                .replace("{{active_lab}}", "active" if nav == "lab" else "")
                .replace("{{content}}", rendered_body)
            )

            with open(out_path, "w", encoding="utf-8") as f:
                f.write(page_html)
            built_files.append(out_path)

    if not quiet:
        print(f"[build.py] Built {len(built_files)} static HTML pages (including dynamic blog & art gallery):")
        for p in built_files:
            print(f"  -> {p}")


def create_new_blog_post(title: str):
    BLOG_SRC_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now()
    date_prefix = now.strftime("%Y-%m-%d")
    timestamp_str = now.strftime("%Y-%m-%d %H:%M")
    slug = f"{date_prefix}-{slugify(title)}"
    out_path = BLOG_SRC_DIR / f"{slug}.md"

    if out_path.exists():
        print(f"[build.py] Blog post already exists: {out_path}")
        return

    template_md = f"""---
title: {title}
nav: blog
date: {timestamp_str}
tag: DEV LOG // TECH COMM
image: {DEFAULT_BLOG_IMAGE}
summary: Write a 1-2 sentence teaser summary of your post here for the blog index card.
---
### Introduction
Write your blog post content here using standard Markdown. You can include code blocks, lists, tables, and images.
"""
    out_path.write_text(template_md, encoding="utf-8")
    print(f"[build.py] Created new blog post: {out_path}")
    build_site()


def get_watched_mtimes():
    mtimes = {}
    if os.path.exists(TEMPLATE_FILE):
        mtimes[TEMPLATE_FILE] = os.path.getmtime(TEMPLATE_FILE)
    for folder in [SRC_DIR, str(ART_DIR)]:
        if os.path.exists(folder):
            for root, _, files in os.walk(folder):
                for f in files:
                    p = os.path.join(root, f)
                    mtimes[p] = os.path.getmtime(p)
    return mtimes


def watch_site():
    print("[build.py] Watching `src/`, `assets/art/`, and `template.html`... (Press Ctrl+C to stop)")
    build_site()
    last_mtimes = get_watched_mtimes()
    try:
        while True:
            time.sleep(0.8)
            current_mtimes = get_watched_mtimes()
            if current_mtimes != last_mtimes:
                print("\n[build.py] Change detected! Rebuilding...")
                build_site()
                last_mtimes = current_mtimes
    except KeyboardInterrupt:
        print("\n[build.py] Stopped watching.")


if __name__ == "__main__":
    if "--new-post" in sys.argv:
        idx = sys.argv.index("--new-post")
        post_title = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else "New Dev Log Entry"
        create_new_blog_post(post_title)
    elif "--watch" in sys.argv or "-w" in sys.argv:
        watch_site()
    else:
        build_site()
