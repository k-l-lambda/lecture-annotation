Convert a PDF ebook into a Segments YAML file for ebook-transcriber `convert-segments`.

## Input

`$ARGUMENTS` should include a PDF path. It may also include preferences such as expected granularity, language for titles, or an output YAML path.

Common forms:

- `<pdf_path>` — inspect the PDF and create a sibling `<stem>.segments.yaml`
- `<pdf_path> --output <segments_yaml_path>` — write YAML to a specific path
- `<pdf_path> --chapters-only` — prefer coarse ranges such as cover, contents, prefaces, chapters, appendix, indexes
- `<pdf_path> --include-subsections` — include major subsections when the table of contents clearly provides page ranges
- `<pdf_path> --title-language en|zh|original` — choose how to write segment titles; default to the book's original/visible title language

## Segments YAML Format

Generate a YAML document accepted by ebook-transcriber segment conversion. The required structure is:

```yaml
source_pdf: "/path/to/book.pdf"
title: "Example Book"
author: "Example Author"
total_pdf_pages: 120
page_numbering_note: >-
  Ranges use PDF page sequence numbers, counted from the cover as page 1.

segments:
  - id: cover
    title: "Cover / title page"
    pdf_pages: [1, 1]
    printed_pages: null
    type: front_matter

  - id: contents
    title: "Contents"
    pdf_pages: [2, 4]
    printed_pages: ["ix", "xi"]
    type: front_matter

  - id: chapter_01
    chapter: 1
    title: "Chapter One"
    pdf_pages: [5, 18]
    printed_pages: [1, 14]
    type: chapter
    note: "Optional notes are allowed and ignored by the converter."
```

Required segment fields:

- `id`: unique filename-safe segment identifier, e.g. `chapter_01`, `appendix`, `index_of_names`.
- `pdf_pages`: two-item inclusive range `[start, end]` using 1-based PDF sequence numbers. Page `1` means the first page in the PDF file, not printed page 1.

Useful optional fields:

- `title`
- `chapter`
- `printed_pages`
- `type`
- `subtitle`
- `note`

Allowed top-level metadata includes `source_pdf`, `title`, `author`, `translator`, `total_pdf_pages`, `page_numbering_note`, and `extraction_note`.

## Steps

1. Parse `$ARGUMENTS`. Treat the first non-option argument as the PDF path.
2. Determine the output YAML path:
   - If `--output <path>` is provided, use it.
   - Otherwise write beside the PDF as `<pdf-stem>.segments.yaml`.
3. Inspect the PDF page count, metadata, and built-in outline/bookmarks when available.
4. Extract text from the contents/table-of-contents pages and likely section-boundary pages.
5. Infer the relationship between printed book pages and PDF sequence pages.
   - Explicitly record this in `page_numbering_note`.
   - Do not use printed page numbers for `pdf_pages` unless they are identical to PDF sequence pages.
6. Create segment ranges that cover the whole PDF without gaps or overlaps when possible.
7. Prefer stable, coarse ebook conversion ranges:
   - `cover`
   - `contents`
   - prefaces/introductions/front matter
   - `chapter_01`, `chapter_02`, ...
   - appendix/bibliography/notes/index/back cover
8. If OCR or page numbering is uncertain, still write the best range and add a concise `note` or `extraction_note` explaining the uncertainty.
9. Validate basic consistency manually or with a parser if available:
   - every segment has `id` and `pdf_pages`
   - `pdf_pages` are inclusive and 1-based
   - start page is not greater than end page
   - segment IDs are unique
   - ranges are ordered and preferably contiguous
10. Report the generated YAML path and any uncertain ranges.

## Recommended Inspection Commands

Use whatever local tools are available. Prefer Python libraries already installed in the environment; do not install dependencies unless the user asks.

With PyPDF2:

```bash
PYTHONIOENCODING=utf-8 python - <<'PY'
from pathlib import Path
from PyPDF2 import PdfReader
pdf = Path(r"$PDF_PATH")
r = PdfReader(str(pdf))
print("pages", len(r.pages))
print("metadata", r.metadata)
outline = getattr(r, "outline", None)
print("outline", type(outline), len(outline) if isinstance(outline, list) else None)
PY
```

Sample page starts:

```bash
PYTHONIOENCODING=utf-8 python - <<'PY'
from PyPDF2 import PdfReader
r = PdfReader(r"$PDF_PATH")
for p in range(1, min(len(r.pages), 40) + 1):
    text = (r.pages[p-1].extract_text() or "").replace("\x00", " ")
    print(f"{p:03d}: {' '.join(text.split()[:80])}")
PY
```

Boundary/title scan example:

```bash
PYTHONIOENCODING=utf-8 python - <<'PY'
from PyPDF2 import PdfReader
r = PdfReader(r"$PDF_PATH")
keywords = ["CONTENTS", "PREFACE", "INTRODUCTION", "CHAPTER", "APPENDIX", "BIBLIOGRAPHY", "INDEX"]
for p in range(1, len(r.pages) + 1):
    text = " ".join(((r.pages[p-1].extract_text() or "").replace("\x00", " ")).split())
    upper = text.upper()
    hits = [k for k in keywords if k in upper[:500]]
    if hits:
        print(f"{p:03d}: {hits}: {text[:220]}")
PY
```

## Command Template for Later Conversion

The YAML produced by this command should be usable with:

```bash
PYTHONPATH=/home/camus/work/ebook-transcriber python3 -m ebook_transcriber.cli convert-segments "$PDF_PATH" "$SEGMENTS_YAML" \
  --output-dir /home/camus/work/ebook-transcriber/output/<book>_segments \
  --output-language zh \
  --verbose
```

## After Running

- Check that the YAML file exists at the intended path.
- Summarize the segment count, total PDF pages, output path, and uncertain ranges.
- If this completes a meaningful milestone, update today's diary according to `devlog` conventions.
