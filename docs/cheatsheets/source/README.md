# Rebuild the English and Japanese PDF translations

Render four translated study-note PDFs while keeping commands identical across languages.

Date: 2026-12-01. Audience: maintainers updating the translations or print layout.

## Source files

- `content.en.json` and `content.ja.json` contain translated prose, section order, sources and limitations.
- `commands.json` supplies every code block in both languages. Comments are English; command arguments and environment variables are preserved from the Chinese guides.
- `render.py` creates two A4 pages for each GPU guide and one A4 page for each UCX guide. It embeds fonts, measures both columns and rejects vertical overflow or illegibly small command text.

The Chinese PDFs in the parent directory are original input artifacts and remain unchanged. Translations are new AI-assisted derivatives; they do not reuse the originals' signed Content Credentials. The profiling page adds a short note that its historical observations and later research validation are documented separately. No printed cluster/debugging command is executed by the renderer.

## Build

Use Python with ReportLab installed. From the repository root:

```sh
python3 docs/cheatsheets/source/render.py
```

For an isolated preview and a layout report:

```sh
python3 docs/cheatsheets/source/render.py \
  --output-dir /tmp/sc26-cheatsheet-preview \
  --report /tmp/sc26-cheatsheet-layout.json
```

The publication environment used ReportLab 4.4.9, Arial regular/bold, Andale Mono, and BIZ UDGothic regular/bold TrueType faces. Fonts are embedded in the PDFs, not redistributed as standalone font files here. `fc-match` locates them by default. On another system, set `SC26_LATIN_FONT`, `SC26_LATIN_BOLD_FONT`, `SC26_MONO_FONT`, `SC26_JAPANESE_FONT` and `SC26_JAPANESE_BOLD_FONT` to suitable embeddable TrueType files. For a Japanese bold face in a collection, `SC26_JAPANESE_BOLD_INDEX` selects its index (default 1 for TTC; 0 for TTF). Different fonts or renderer versions can change layout and output hashes.

English and Japanese use distinct ReportLab font-family names: dynamic font registrations cannot be replaced by reusing a name. Japanese font registration also verifies representative glyph coverage.

## Verify changes

Render every page with Poppler (`pdftoppm`) and inspect it for clipping, overlap and missing glyphs. Use `pdffonts` to confirm embedded Japanese fonts, and `pdftotext` or pypdf to check Japanese extraction as well as display. Compare all noncomment command lines and numeric observations against the shared source. Update the parent `provenance.json`, `SHA256SUMS` and `translation-checks.json` after accepted changes.
