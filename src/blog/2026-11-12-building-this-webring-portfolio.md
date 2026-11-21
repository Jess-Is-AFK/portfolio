---
title: Building a Lynx-Friendly Web 1.0/2.0 Portfolio with Python & Catppuccin
nav: blog
date: 2026-11-12 10:56 CST
tag: DOCS-AS-CODE // WEB DEV
image: assets/blog/crt-terminal-post.svg
summary: Why I ditched heavy JavaScript frameworks and site builders in favor of a zero-dependency Python static generator, Pandoc .docx/DITA pipelines, and Catppuccin Latte/Mocha styling.
---
### Why Hand-Code a Web 1.0 / 2.0 Portfolio in 2026?
Modern web portfolios often ship megabytes of unnecessary JavaScript bundles just to render a resume and three writing samples. For my Technical Communication portfolio, I wanted an architecture that felt right at home in a classic indie webring while embracing modern **Docs-as-Code** automation.

### Key Architectural Decisions
- **Zero-Dependency Static Generation (`build.py`):** Every page compiles down to pure, semantic HTML5 that loads instantaneously and works seamlessly in text-mode browsers like `lynx`.
- **Dual Catppuccin Palette:** Starts on a high-contrast **Catppuccin Latte** warm paper canvas for effortless long-form reading, with a persistent title-bar toggle for **Catppuccin Mocha**.
- **Automated Pandoc & DITA Pipelines (`import_docx.py`):** Converts Word (`.docx`) assignments, standalone `.pdf` artifacts, and modular DITA XML maps (`.ditamap`) directly into styled portfolio pages.
