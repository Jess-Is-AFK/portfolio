#!/usr/bin/env python3
"""
import_docx.py (v2) — Portfolio Sample Manager (.docx & .pdf Importer, Card Indexer & Sample Remover)
- Converts Microsoft Word (.docx) files via Pandoc into Markdown in `src/samples/`
- Imports standalone PDF (.pdf) files directly into `assets/samples/<slug>.pdf` and builds an
  embedded HTML5 `<object>` PDF viewer page in `src/samples/<slug>.md` (with Lynx/mobile fallback)
- Automatically appends (or removes & renumbers) `.sample-card` entries in `src/samples.html`
- Triggers `build.py` to recompile static HTML

Usage Examples:
  # Import a PDF file (using --pdf or passing the .pdf path directly):
  python3 import_docx.py --pdf "Keeler_Jessica_ A3_Persona.pdf" \
    --slug ux-persona-amelia-watson \
    --title "User Persona: Amelia Watson (The Creative Returner)" \
    --doc-type "UX & CONTENT STRATEGY PERSONA" \
    --audience "ACADEMIC WEB STAKEHOLDERS & ADVISORS" \
    --summary "Visual UX and content strategy persona profiling a returning, self-funded UNT Technical Communication student."

  # Import a Word (.docx) file via Pandoc:
  python3 import_docx.py "~/Documents/GA4_Report.docx" --title "GA4 Web Analytics Evaluation"

  # Batch-import all .docx AND .pdf files in ./docx_inbox/:
  python3 import_docx.py --inbox

  # List all current writing samples:
  python3 import_docx.py --list

  # Remove any writing sample (deletes .md, .html, extracted media, .pdf, and index card):
  python3 import_docx.py --remove ux-persona-amelia-watson
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

SRC_SAMPLES_DIR = Path("src/samples")
COMPILED_SAMPLES_DIR = Path("samples")
SAMPLES_INDEX_FILE = Path("src/samples.html")
ASSETS_SAMPLES_DIR = Path("assets/samples")
INBOX_DIR = Path("docx_inbox")


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "sample"


def title_from_filename(filepath: Path) -> str:
    stem = re.sub(r"[-_]+", " ", filepath.stem)
    stem = re.sub(r"\s+", " ", stem)
    return stem.strip().title()


def check_pandoc():
    if not shutil.which("pandoc"):
        print("Error: `pandoc` was not found in your PATH.", file=sys.stderr)
        print("Install it via your package manager (`pacman -S pandoc`, `emerge app-text/pandoc`, or `brew install pandoc`).", file=sys.stderr)
        sys.exit(1)


def renumber_sample_cards(html: str) -> str:
    """Re-numbers `<h3>1. Title</h3>` inside `.sample-card` blocks sequentially."""
    counter = 0

    def repl(match):
        nonlocal counter
        counter += 1
        prefix, old_num, title_rest = match.group(1), match.group(2), match.group(3)
        return f"{prefix}{counter}. {title_rest}"

    return re.sub(
        r'(<div class="sample-card">\s*<div class="sample-meta">.*?</div>\s*<h3>)(\d+\.\s*)?(.*?</h3>)',
        repl,
        html,
        flags=re.DOTALL,
    )


def list_samples():
    print("Current Writing Samples in `src/samples/`:")
    if not SRC_SAMPLES_DIR.exists():
        print("  (none)")
        return
    files = sorted(SRC_SAMPLES_DIR.glob("*.md"))
    if not files:
        print("  (none)")
        return
    for f in files:
        slug = f.stem
        media_dir = ASSETS_SAMPLES_DIR / slug
        pdf_file = ASSETS_SAMPLES_DIR / f"{slug}.pdf"
        media_count = sum(1 for _ in media_dir.rglob("*") if _.is_file()) if media_dir.exists() else 0
        kind = "embedded PDF" if pdf_file.exists() else f"markdown ({media_count} images)"
        print(f"  - {slug:<32} [{kind}] (src: {f})")


def remove_sample(slug_or_name: str, run_build: bool = True):
    """Removes a writing sample's Markdown, compiled HTML, extracted media, copied PDF, and card in src/samples.html."""
    slug = slug_or_name.replace(".md", "").replace(".html", "").replace(".pdf", "").split("/")[-1].strip()

    md_file = SRC_SAMPLES_DIR / f"{slug}.md"
    html_file = COMPILED_SAMPLES_DIR / f"{slug}.html"
    media_dir = ASSETS_SAMPLES_DIR / slug
    pdf_file = ASSETS_SAMPLES_DIR / f"{slug}.pdf"

    removed_any = False
    if md_file.exists():
        md_file.unlink()
        print(f"[remove] Deleted source Markdown: {md_file}")
        removed_any = True
    if html_file.exists():
        html_file.unlink()
        print(f"[remove] Deleted compiled HTML:   {html_file}")
        removed_any = True
    if media_dir.exists():
        shutil.rmtree(media_dir)
        print(f"[remove] Deleted extracted media: {media_dir}/")
        removed_any = True
    if pdf_file.exists():
        pdf_file.unlink()
        print(f"[remove] Deleted embedded PDF:    {pdf_file}")
        removed_any = True

    if SAMPLES_INDEX_FILE.exists():
        html = SAMPLES_INDEX_FILE.read_text(encoding="utf-8")
        pattern = re.compile(
            r'\s*<div class="sample-card">(?:(?!<div class="sample-card">).)*?href="samples/'
            + re.escape(slug)
            + r'\.html".*?</div>',
            flags=re.DOTALL,
        )
        new_html, count = pattern.subn("", html)
        if count > 0:
            new_html = renumber_sample_cards(new_html)
            SAMPLES_INDEX_FILE.write_text(new_html, encoding="utf-8")
            print(f"[remove] Removed card for `{slug}` and renumbered remaining cards in {SAMPLES_INDEX_FILE}")
            removed_any = True

    if not removed_any:
        print(f"[remove] No files or cards found matching slug '{slug}'. Run `--list` to see active sample slugs.")
        return

    if run_build and Path("build.py").exists():
        subprocess.run([sys.executable, "build.py"], check=True)


def clean_pandoc_markdown(md: str, slug: str) -> str:
    md = re.sub(
        r"!\[([^\]]*)\]\((assets/samples/[^)]+)\)",
        r'<img src="../\2" alt="\1" style="max-width:100%; height:auto; border:2px solid var(--border-light); margin:10px 0;">',
        md,
    )
    cleaned_lines = []
    for line in md.splitlines():
        if line.startswith("# "):
            cleaned_lines.append("### " + line[2:])
        elif line.startswith("## "):
            cleaned_lines.append("### " + line[3:])
        else:
            cleaned_lines.append(line)
    md = "\n".join(cleaned_lines)

    md = re.sub(
        r"^>\s*\*\*(CAUTION|WARNING|DANGER)([^\n]*)",
        r"> [!CAUTION] **\1\2",
        md,
        flags=re.IGNORECASE | re.MULTILINE,
    )
    md = re.sub(
        r"^>\s*\*\*(NOTE|TIP)([^\n]*)",
        r"> [!TIP] **\1\2",
        md,
        flags=re.IGNORECASE | re.MULTILINE,
    )
    return md.strip()


def extract_first_paragraph_summary(md: str, max_chars: int = 220) -> str:
    for line in md.splitlines():
        s = line.strip()
        if not s or s.startswith(("#", ">", "-", "*", "|", "<", "!", "```")):
            continue
        if re.match(r"^\d+\.", s):
            continue
        clean = re.sub(r"[*_`]", "", s)
        clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
        if len(clean) > 30:
            return clean[:max_chars].rsplit(" ", 1)[0] + "..." if len(clean) > max_chars else clean
    return "Technical documentation deliverable covering audience analysis, structured methodology, and actionable procedures."


def update_samples_index(
    slug: str,
    title: str,
    doc_type: str,
    audience: str,
    summary: str,
    pdf_rel_path: str = None,
):
    if not SAMPLES_INDEX_FILE.exists():
        return

    html = SAMPLES_INDEX_FILE.read_text(encoding="utf-8")
    target_href = f'href="samples/{slug}.html"'

    if target_href in html:
        print(f"[import] Card for `samples/{slug}.html` already exists in {SAMPLES_INDEX_FILE}; skipping duplicate card.")
        return

    existing_count = len(re.findall(r'<div class="sample-card">', html))
    next_num = existing_count + 1

    if pdf_rel_path:
        links_html = (
            f'<a href="samples/{slug}.html" class="btn-link">View Embedded PDF &amp; Analysis &rarr;</a>\n'
            f'            <a href="{pdf_rel_path}" class="btn-link" target="_blank" style="margin-left: 6px;">Direct PDF &#8599;</a>'
        )
    else:
        links_html = f'<a href="samples/{slug}.html" class="btn-link">Read Interactive HTML Guide &rarr;</a>'

    new_card = f"""
          <div class="sample-card">
            <div class="sample-meta">{doc_type.upper()} // {audience.upper()}</div>
            <h3>{next_num}. {title}</h3>
            <p>
              {summary}
            </p>
            {links_html}
          </div>"""

    if '<div class="card-grid">' in html and html.rstrip().endswith("</div>"):
        last_div_idx = html.rfind("</div>")
        updated_html = html[:last_div_idx].rstrip() + "\n" + new_card + "\n        </div>\n"
        SAMPLES_INDEX_FILE.write_text(updated_html, encoding="utf-8")
        print(f"[import] Added Card #{next_num} ('{title}') to {SAMPLES_INDEX_FILE}")


def import_pdf_sample(
    pdf_path: Path,
    title: str = None,
    slug: str = None,
    doc_type: str = "VISUAL DESIGN & TECHNICAL ARTIFACT",
    audience: str = "STAKEHOLDERS & TECHNICAL READERS",
    summary: str = None,
    no_card: bool = False,
) -> Path:
    """Copies a PDF into `assets/samples/<slug>.pdf`, creates an embedded `<object>` viewer wrapper in `src/samples/<slug>.md`, and adds a card."""
    pdf_path = pdf_path.expanduser().resolve()
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    resolved_title = title or title_from_filename(pdf_path)
    resolved_slug = slug or slugify(resolved_title)

    SRC_SAMPLES_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_SAMPLES_DIR.mkdir(parents=True, exist_ok=True)

    dest_pdf = ASSETS_SAMPLES_DIR / f"{resolved_slug}.pdf"
    shutil.copy2(pdf_path, dest_pdf)

    resolved_summary = (
        summary
        or f"Standalone visual technical communication artifact ({pdf_path.name}). Embedded below for interactive inspection or direct download."
    )

    out_md_path = SRC_SAMPLES_DIR / f"{resolved_slug}.md"

    wrapper_md = f"""---
title: {resolved_title}
nav: samples
---
[&larr; Back to Writing Samples](../samples.html){{.btn-link}}

## // {resolved_title}
<div class="sample-meta">DOCUMENT TYPE: {doc_type.upper()} | TARGET AUDIENCE: {audience.upper()}</div>

### Project Context & Overview
{resolved_summary}

<p style="margin: 12px 0;"><a href="../assets/samples/{resolved_slug}.pdf" class="btn-link" target="_blank">&#128196; Open Full-Screen PDF</a> <a href="../assets/samples/{resolved_slug}.pdf" class="btn-link" download style="margin-left: 8px;">&#128190; Download Original PDF</a></p>

<div class="bevel-in" style="padding: 6px; background: var(--ctp-crust); margin-top: 12px;">
  <object data="../assets/samples/{resolved_slug}.pdf#view=FitH" type="application/pdf" width="100%" height="780px" style="display: block; border: none;">
    <div class="admonition admonition-tip" style="margin: 10px;">
      <strong>PDF VIEWER FALLBACK (TEXT-MODE / MOBILE):</strong> Your current browser does not render inline PDF objects. <a href="../assets/samples/{resolved_slug}.pdf" target="_blank">Download or open {resolved_slug}.pdf directly</a> to view the full visual layout.
    </div>
  </object>
</div>
"""

    out_md_path.write_text(wrapper_md, encoding="utf-8")
    print(f"[import_pdf] Copied '{pdf_path.name}' -> {dest_pdf}")
    print(f"[import_pdf] Created embedded viewer wrapper -> {out_md_path}")

    if not no_card:
        update_samples_index(
            slug=resolved_slug,
            title=resolved_title,
            doc_type=doc_type,
            audience=audience,
            summary=resolved_summary,
            pdf_rel_path=f"assets/samples/{resolved_slug}.pdf",
        )

    return out_md_path



import html as _html
import xml.etree.ElementTree as _ET
import zipfile as _zipfile

def _render_inline_dita(elem) -> str:
    parts = []
    if elem.text:
        parts.append(_html.escape(elem.text))
    for child in elem:
        tag = child.tag.lower()
        inner = _render_inline_dita(child)
        if tag in ("codeph", "cmdname", "filepath"):
            parts.append(f"<code>{inner}</code>")
        elif tag == "b":
            parts.append(f"<strong>{inner}</strong>")
        elif tag == "i":
            parts.append(f"<em>{inner}</em>")
        else:
            parts.append(inner)
        if child.tail:
            parts.append(_html.escape(child.tail))
    return "".join(parts).strip()

def _render_dita_table(table_elem) -> str:
    tgroup = table_elem.find("tgroup")
    if tgroup is None:
        return ""
    out = ['<table class="bevel-out" style="width:100%; border-collapse:collapse; margin:12px 0; font-size:13px;">']
    thead = tgroup.find("thead")
    if thead is not None:
        out.append("<thead>")
        for row in thead.findall("row"):
            out.append("<tr>")
            for entry in row.findall("entry"):
                out.append(f'<th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">{_render_inline_dita(entry)}</th>')
            out.append("</tr>")
        out.append("</thead>")
    tbody = tgroup.find("tbody")
    if tbody is not None:
        out.append("<tbody>")
        for row in tbody.findall("row"):
            out.append("<tr>")
            for entry in row.findall("entry"):
                out.append(f'<td style="border:1px solid var(--border-dark); padding:6px 8px;">{_render_inline_dita(entry)}</td>')
            out.append("</tr>")
        out.append("</tbody>")
    out.append("</table>")
    return "".join(out)

def _parse_dita_topic_file(dita_path: Path, rel_asset_dir: str) -> dict:
    raw_xml = dita_path.read_text(encoding="utf-8").strip()
    root = _ET.fromstring(raw_xml)
    topic_type = root.tag.upper()
    topic_id = root.attrib.get("id", dita_path.stem)
    title = _render_inline_dita(root.find("title")) if root.find("title") is not None else dita_path.stem
    shortdesc = _render_inline_dita(root.find("shortdesc")) if root.find("shortdesc") is not None else ""
    prolog = root.find("prolog")
    author, revised, audience_str = "Jessica Keeler", "", "Linux Poweruser"
    if prolog is not None:
        if prolog.find("author") is not None and prolog.find("author").text:
            author = prolog.find("author").text.strip()
        crit = prolog.find("critdates")
        if crit is not None and crit.find("revised") is not None:
            revised = crit.find("revised").attrib.get("modified", "")
        meta = prolog.find("metadata")
        if meta is not None and meta.find("audience") is not None:
            aud = meta.find("audience")
            audience_str = f"{aud.attrib.get('othertype', '')} ({aud.attrib.get('experiencelevel', '')})".strip(" ()")
    body_lines = []
    if shortdesc:
        body_lines.append(f'<p style="font-style:italic; color:var(--text-muted); margin-top:4px;">{shortdesc}</p>')
    conbody = root.find("conbody")
    if conbody is not None:
        for child in conbody:
            ctag = child.tag.lower()
            if ctag == "p":
                body_lines.append(f"<p>{_render_inline_dita(child)}</p>")
            elif ctag == "ul":
                items = "".join(f"<li>{_render_inline_dita(li)}</li>" for li in child.findall("li"))
                body_lines.append(f"<ul>{items}</ul>")
            elif ctag == "note":
                ntype = child.attrib.get("type", "note").upper()
                cls = "admonition-caution" if ntype in ("IMPORTANT", "CAUTION", "WARNING", "DANGER") else "admonition-tip"
                body_lines.append(f'<div class="admonition {cls}"><strong>{ntype}:</strong> {_render_inline_dita(child)}</div>')
    taskbody = root.find("taskbody")
    if taskbody is not None:
        prereq = taskbody.find("prereq")
        if prereq is not None:
            body_lines.append(f'<div class="admonition admonition-tip"><strong>PREREQUISITES:</strong> {_render_inline_dita(prereq)}</div>')
        context = taskbody.find("context")
        if context is not None:
            body_lines.append(f"<p><strong>Context:</strong> {_render_inline_dita(context)}</p>")
        steps = taskbody.find("steps")
        if steps is not None:
            step_items = []
            for step in steps.findall("step"):
                cmd_el, info_el, res_el = step.find("cmd"), step.find("info"), step.find("stepresult")
                s_parts = []
                if cmd_el is not None:
                    s_parts.append(f"<strong>{_render_inline_dita(cmd_el)}</strong>")
                if info_el is not None:
                    cb = info_el.find("codeblock")
                    if cb is not None and cb.text:
                        s_parts.append(f'<pre class="code-block" style="margin:6px 0;">{_html.escape(cb.text.strip())}</pre>')
                    else:
                        s_parts.append(f'<div style="margin-top:4px;">{_render_inline_dita(info_el)}</div>')
                if res_el is not None:
                    s_parts.append(f'<div style="font-size:12.5px; color:var(--text-muted); margin-top:4px;"><em>Step Result:</em> {_render_inline_dita(res_el)}</div>')
                step_items.append(f'<li style="margin-bottom:10px;">{"".join(s_parts)}</li>')
            body_lines.append(f'<ol class="step-list">{"".join(step_items)}</ol>')
    refbody = root.find("refbody")
    if refbody is not None:
        for sec in refbody.findall("section"):
            stitle = sec.find("title")
            if stitle is not None:
                body_lines.append(f'<h4 style="font-family:var(--font-mono); color:var(--ctp-mauve); margin:14px 0 6px 0;">{_render_inline_dita(stitle)}</h4>')
            for child in sec:
                if child.tag.lower() == "table":
                    body_lines.append(_render_dita_table(child))
                elif child.tag.lower() == "p":
                    body_lines.append(f"<p>{_render_inline_dita(child)}</p>")
    return {
        "filename": dita_path.name,
        "topic_type": topic_type,
        "topic_id": topic_id,
        "title": title,
        "author": author,
        "revised": revised,
        "audience": audience_str,
        "rendered_html": "\n".join(body_lines),
        "raw_xml": raw_xml,
        "download_url": f"{rel_asset_dir}/{dita_path.name}",
    }

def import_dita_map(
    ditamap_path: Path,
    title: str = None,
    slug: str = None,
    doc_type: str = "STRUCTURED AUTHORING (DITA 1.3 XML)",
    audience: str = "LINUX POWERUSERS & SYSTEMS ENGINEERS",
    summary: str = None,
    no_card: bool = False,
) -> Path:
    """Imports a .ditamap and all referenced .dita topic files into a single interactive showcase page + downloadable .zip."""
    ditamap_path = ditamap_path.expanduser().resolve()
    raw_map = ditamap_path.read_text(encoding="utf-8").strip()
    map_root = _ET.fromstring(raw_map)
    map_title = _render_inline_dita(map_root.find("title")) if map_root.find("title") is not None else title_from_filename(ditamap_path)
    resolved_title = title or map_title
    resolved_slug = slug or slugify(resolved_title)

    asset_dir = ASSETS_SAMPLES_DIR / resolved_slug
    asset_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ditamap_path, asset_dir / ditamap_path.name)

    # Locate topic files referenced by <topicref href="...">
    topic_files = []
    for tref in map_root.findall(".//topicref"):
        href = tref.attrib.get("href", "")
        if not href:
            continue
        candidate1 = (ditamap_path.parent / href).resolve()
        candidate2 = (ditamap_path.parent / Path(href).name).resolve()
        target = candidate1 if candidate1.exists() else (candidate2 if candidate2.exists() else None)
        if target and target.exists():
            dest_t = asset_dir / target.name
            shutil.copy2(target, dest_t)
            topic_files.append(dest_t)

    zip_name = f"{resolved_slug}-dita-package.zip"
    zip_path = asset_dir / zip_name
    with _zipfile.ZipFile(zip_path, "w", _zipfile.ZIP_DEFLATED) as zf:
        zf.write(asset_dir / ditamap_path.name, ditamap_path.name)
        for tf in topic_files:
            zf.write(tf, f"topics/{tf.name}")

    rel_asset_dir = f"../assets/samples/{resolved_slug}"
    parsed_topics = [_parse_dita_topic_file(tf, rel_asset_dir) for tf in topic_files]
    resolved_summary = summary or f"Modular DITA XML documentation suite ({len(parsed_topics)} topics) with rendered Concept, Task, and Reference output and inspectable XML source."

    md_lines = [
        "---",
        f"title: {resolved_title}",
        "nav: samples",
        "---",
        "[&larr; Back to Writing Samples](../samples.html){.btn-link}",
        "",
        f"## // {resolved_title} (`{ditamap_path.name}`)",
        f'<div class="sample-meta">DOCUMENT TYPE: {doc_type.upper()} | DELIVERABLE: 1 ROOT MAP + {len(parsed_topics)} MODULAR TOPICS</div>',
        "",
        resolved_summary,
        "",
        f'<p style="margin: 12px 0;"><a href="{rel_asset_dir}/{zip_name}" class="btn-link" download>&#128230; Download Complete DITA XML Package (.zip)</a> <a href="{rel_asset_dir}/{ditamap_path.name}" class="btn-link" target="_blank" style="margin-left: 6px;">&#128196; Raw {ditamap_path.name}</a></p>',
        "",
        f"### 1. Root DITA Map & Topic Hierarchy (`{ditamap_path.name}`)",
        "| Info Type | Topic Title | Source File | Quick Jump |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for t in parsed_topics:
        md_lines.append(f'| **{t["topic_type"]}** | {t["title"]} | `{t["filename"]}` | [Jump to Topic &darr;](#{t["topic_id"]}) |')
    md_lines.extend(["", "```xml", raw_map, "```", "", "### 2. Modular DITA Topics (Rendered Output + Inspectable XML Source)", ""])
    for idx, t in enumerate(parsed_topics, 1):
        meta_badge = f'DITA {t["topic_type"]} // ID: {t["topic_id"]} // AUTHOR: {t["author"].upper()} // REVISED: {t["revised"]} // AUDIENCE: {t["audience"].upper()}'
        md_lines.append(f'<div id="{t["topic_id"]}" class="sample-card" style="margin-bottom: 20px;">')
        md_lines.append(f'<div class="sample-meta">{_html.escape(meta_badge)}</div>')
        md_lines.append(f'<h3 style="margin-top: 4px;">2.{idx} [{t["topic_type"]}] {t["title"]}</h3>')
        for bline in t["rendered_html"].splitlines():
            md_lines.append(bline)
        md_lines.append(f'<details style="margin-top: 12px; border: 1px solid var(--border-light); background: var(--win-bg); padding: 6px 10px;"><summary style="cursor: pointer; font-family: var(--font-mono); font-size: 12px; font-weight: bold; color: var(--ctp-lavender);">&#9654; View Raw DITA XML Source ({t["filename"]}) &mdash; <a href="{t["download_url"]}" download style="margin-left:6px;">[Download .dita]</a></summary>')
        md_lines.extend(["", "```xml", t["raw_xml"], "```", "", "</details>", "</div>", ""])

    out_md_path = SRC_SAMPLES_DIR / f"{resolved_slug}.md"
    out_md_path.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"[import_dita] Built {out_md_path} ({len(parsed_topics)} topics) + {zip_path}")
    if not no_card:
        update_samples_index(slug=resolved_slug, title=resolved_title, doc_type=doc_type, audience=audience, summary=resolved_summary)
    return out_md_path


def convert_docx(
    docx_path: Path,
    title: str = None,
    slug: str = None,
    doc_type: str = "TECHNICAL WRITING SAMPLE",
    audience: str = "TECHNICAL & GENERAL READERS",
    summary: str = None,
    no_card: bool = False,
) -> Path:
    check_pandoc()
    docx_path = docx_path.expanduser().resolve()
    if not docx_path.exists():
        raise FileNotFoundError(f"File not found: {docx_path}")

    resolved_title = title or title_from_filename(docx_path)
    resolved_slug = slug or slugify(resolved_title)

    SRC_SAMPLES_DIR.mkdir(parents=True, exist_ok=True)
    media_dir = ASSETS_SAMPLES_DIR / resolved_slug
    media_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        "pandoc",
        str(docx_path),
        "--from=docx",
        "--to=gfm",
        "--wrap=none",
        f"--extract-media={media_dir.as_posix()}",
    ]

    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    body_md = clean_pandoc_markdown(result.stdout, resolved_slug)
    resolved_summary = summary or extract_first_paragraph_summary(body_md)

    out_md_path = SRC_SAMPLES_DIR / f"{resolved_slug}.md"

    frontmatter_and_header = f"""---
title: {resolved_title}
nav: samples
---
[&larr; Back to Writing Samples](../samples.html){{.btn-link}}

## // {resolved_title}
<div class="sample-meta">DOCUMENT TYPE: {doc_type.upper()} | TARGET AUDIENCE: {audience.upper()}</div>

{body_md}
"""

    out_md_path.write_text(frontmatter_and_header, encoding="utf-8")
    print(f"[import_docx] Imported '{docx_path.name}' -> {out_md_path}")

    if not no_card:
        update_samples_index(
            slug=resolved_slug,
            title=resolved_title,
            doc_type=doc_type,
            audience=audience,
            summary=resolved_summary,
        )

    return out_md_path



BLOG_SRC_DIR = Path("src/blog")
COMPILED_BLOG_DIR = Path("blog")
ASSETS_BLOG_DIR = Path("assets/blog")
BLOG_INBOX_DIR = Path("blog_inbox")
DEFAULT_BLOG_IMAGE = "assets/blog/crt-terminal-post.svg"

from datetime import datetime as _datetime

def convert_blog_docx(
    docx_path: Path,
    title: str = None,
    slug: str = None,
    tag: str = "DEV LOG // TECH COMM",
    image: str = None,
    summary: str = None,
    date_str: str = None,
) -> Path:
    """Converts a .docx file in `blog_inbox/` (or via `--blog`) into a timestamped blog post in `src/blog/`."""
    check_pandoc()
    docx_path = docx_path.expanduser().resolve()
    if not docx_path.exists():
        raise FileNotFoundError(f"Blog .docx not found: {docx_path}")

    now = _datetime.now()
    resolved_title = title or title_from_filename(docx_path)
    base_slug = slug or slugify(resolved_title)
    if not re.match(r"^\d{4}-\d{2}-\d{2}-", base_slug):
        resolved_slug = f"{now.strftime('%Y-%m-%d')}-{base_slug}"
    else:
        resolved_slug = base_slug

    resolved_date = date_str or now.strftime("%Y-%m-%d %H:%M")

    BLOG_SRC_DIR.mkdir(parents=True, exist_ok=True)
    media_dir = ASSETS_BLOG_DIR / resolved_slug
    media_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        "pandoc",
        str(docx_path),
        "--from=docx",
        "--to=gfm",
        "--wrap=none",
        f"--extract-media={media_dir.as_posix()}",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    raw_md = result.stdout

    # If no explicit --image was passed, check if Pandoc extracted an image from the .docx and use the first one as the card thumbnail!
    first_img_match = re.search(r"!\[[^\]]*\]\((assets/blog/[^)]+)\)", raw_md)
    resolved_image = image or (first_img_match.group(1) if first_img_match else DEFAULT_BLOG_IMAGE)

    # Rewrite inline image paths for `blog/<slug>.html` (`../assets/blog/...`)
    body_md = re.sub(
        r"!\[([^\]]*)\]\((assets/blog/[^)]+)\)",
        r'<img src="../\2" alt="\1" style="max-width:100%; height:auto; border:2px solid var(--border-light); margin:10px 0;">',
        raw_md,
    )
    body_md = clean_pandoc_markdown(body_md, resolved_slug)
    resolved_summary = summary or extract_first_paragraph_summary(body_md)

    out_md_path = BLOG_SRC_DIR / f"{resolved_slug}.md"
    post_md = f"""---
title: {resolved_title}
nav: blog
date: {resolved_date}
tag: {tag}
image: {resolved_image}
summary: {resolved_summary}
---
{body_md}
"""
    out_md_path.write_text(post_md, encoding="utf-8")
    print(f"[import_blog] Imported blog post '{docx_path.name}' -> {out_md_path} (date: {resolved_date})")
    return out_md_path

def remove_blog_post(slug_or_name: str, run_build: bool = True):
    slug = slug_or_name.replace(".md", "").replace(".html", "").split("/")[-1].strip()
    md_file = BLOG_SRC_DIR / f"{slug}.md"
    html_file = COMPILED_BLOG_DIR / f"{slug}.html"
    media_dir = ASSETS_BLOG_DIR / slug

    removed = False
    if md_file.exists():
        md_file.unlink()
        print(f"[remove_blog] Deleted {md_file}")
        removed = True
    if html_file.exists():
        html_file.unlink()
        print(f"[remove_blog] Deleted {html_file}")
        removed = True
    if media_dir.exists():
        shutil.rmtree(media_dir)
        print(f"[remove_blog] Deleted {media_dir}/")
        removed = True
    if not removed:
        print(f"[remove_blog] No blog post found matching slug '{slug}'.")
        return
    if run_build and Path("build.py").exists():
        subprocess.run([sys.executable, "build.py"], check=True)


def main():
    parser = argparse.ArgumentParser(
        description="Manage portfolio writing samples: import .docx via Pandoc, import .pdf as embedded viewer pages, list samples, or remove samples."
    )
    parser.add_argument("input_files", nargs="*", help="Path(s) to .docx or .pdf file(s) to import")
    parser.add_argument("--pdf", action="append", default=[], metavar="PDF_PATH", help="Import a standalone PDF file with an embedded viewer page (can also pass .pdf files positionally)")
    parser.add_argument("--inbox", action="store_true", help="Import all .docx and .pdf files inside ./docx_inbox/")
    parser.add_argument("--blog", action="store_true", help="Import the input .docx file(s) as Blog Posts into src/blog/")
    parser.add_argument("--blog-inbox", action="store_true", help="Import all .docx files inside ./blog_inbox/ as Blog Posts")
    parser.add_argument("--remove-blog", metavar="BLOG_SLUG", help="Remove a blog post by slug")
    parser.add_argument("--image", help="Custom cover image path (e.g. assets/blog/my-cover.png) for a blog post")
    parser.add_argument("--date", help="Custom date/time string (e.g. '2026-11-12 10:56 CST') for a blog post")
    parser.add_argument("--list", action="store_true", help="List all active writing samples and their slugs")
    parser.add_argument("--remove", metavar="SLUG", help="Remove a sample by slug (deletes .md, .html, extracted images, .pdf, and index card)")
    parser.add_argument("--title", help="Custom document title (when importing a single file)")
    parser.add_argument("--slug", help="Custom output filename slug (e.g. 'ux-persona-amelia-watson')")
    parser.add_argument("--doc-type", default=None, help="Metadata badge label")
    parser.add_argument("--audience", default=None, help="Target audience metadata label")
    parser.add_argument("--summary", help="Custom 1-2 sentence summary for the card on samples.html and PDF overview")
    parser.add_argument("--no-card", action="store_true", help="Skip adding a card entry to src/samples.html")
    parser.add_argument("--no-build", action="store_true", help="Skip running build.py after import/remove")

    args = parser.parse_args()

    if args.list:
        list_samples()
        return

    if args.remove:
        remove_sample(args.remove, run_build=not args.no_build)
        return
    if args.remove_blog:
        remove_blog_post(args.remove_blog, run_build=not args.no_build)
        return
    if args.blog_inbox:
        BLOG_INBOX_DIR.mkdir(exist_ok=True)
        b_files = sorted(BLOG_INBOX_DIR.glob('*.docx'))
        if not b_files:
            print('[import_blog] No .docx files found in ./blog_inbox/')
            return
        for bf in b_files:
            convert_blog_docx(bf, tag=args.doc_type or 'DEV LOG // TECH COMM', image=args.image, date_str=args.date)
        if not args.no_build and Path('build.py').exists():
            subprocess.run([sys.executable, 'build.py'], check=True)
        return

    targets = [Path(p) for p in args.input_files] + [Path(p) for p in args.pdf]
    if args.inbox:
        INBOX_DIR.mkdir(exist_ok=True)
        inbox_files = sorted(
            f for f in INBOX_DIR.iterdir()
            if f.is_file() and f.suffix.lower() in {".docx", ".pdf", ".ditamap"}
        )
        if not inbox_files:
            print(f"[import] No .docx or .pdf files found in ./{INBOX_DIR}/")
            return
        targets.extend(inbox_files)

    if not targets:
        parser.print_help()
        sys.exit(0)

    for file_path in targets:
        t = args.title if len(targets) == 1 else None
        s = args.slug if len(targets) == 1 else None
        sum_text = args.summary if len(targets) == 1 else None

        if args.blog:
            convert_blog_docx(file_path, title=t, slug=s, tag=args.doc_type or "DEV LOG // TECH COMM", image=args.image, summary=sum_text, date_str=args.date)
        elif file_path.suffix.lower() == ".ditamap":
            dt = args.doc_type or "STRUCTURED AUTHORING (DITA 1.3 XML)"
            aud = args.audience or "LINUX POWERUSERS & SYSTEMS ENGINEERS"
            import_dita_map(file_path, title=t, slug=s, doc_type=dt, audience=aud, summary=sum_text, no_card=args.no_card)
        elif file_path.suffix.lower() == ".pdf":
            dt = args.doc_type or "UX & CONTENT STRATEGY ARTIFACT"
            aud = args.audience or "STAKEHOLDERS & TECHNICAL READERS"
            import_pdf_sample(
                file_path,
                title=t,
                slug=s,
                doc_type=dt,
                audience=aud,
                summary=sum_text,
                no_card=args.no_card,
            )
        else:
            dt = args.doc_type or "TECHNICAL WRITING SAMPLE"
            aud = args.audience or "TECHNICAL & GENERAL READERS"
            convert_docx(
                file_path,
                title=t,
                slug=s,
                doc_type=dt,
                audience=aud,
                summary=sum_text,
                no_card=args.no_card,
            )

    if not args.no_build and Path("build.py").exists():
        print("[import] Running build.py to compile updated HTML...")
        subprocess.run([sys.executable, "build.py"], check=True)


if __name__ == "__main__":
    main()
