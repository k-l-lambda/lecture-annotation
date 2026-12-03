---
name: lecture-annotation
description: "Turn a course video (YouTube or a local mp4) into Chinese annotation notes published to the lecture-annotation site: download, ASR, segmentation, key frames, LLM annotation, quality gate, publish. Includes the fixes for overlapping paragraphs, repeated explanations and screenshots that do not match the current subtitles. Use when annotating a lecture, processing a playlist, or repairing a published lecture whose paragraphs or screenshots are wrong."
---

# Lecture annotation

Turn one lecture into `lectures/yt-<VIDEO_ID>/lecture_notes.md` plus a `frames/`
directory, then publish it to this site.

This document is written to be usable by anyone with the `stream-polyglot`
repository. Machine-specific values — absolute paths, proxy and service
addresses, API endpoints, the model names available on the configured gateway,
and timings measured on the development workstation — live in `doc.local.md`
beside this file, which is **not committed**. Fill that in before running, and
never copy those values back into this guide.

## Why not run the old pipeline as-is

The default annotation path (`lecture_annotator.pipeline`) has three recurring
defects:

1. **Paragraph division.** Paragraphs are split on subtitle gaps, so they break
   mid-sentence and neighbouring paragraphs contain each other's content.
2. **Repeated explanation.** The prompt receives only the first 300 characters
   of the previous three annotations, so the model cannot see what has already
   been explained and re-defines concepts in every paragraph.
3. **Mismatched screenshots.** The frame at a paragraph's start often still
   shows the previous topic; asked to "describe the screenshot", the model
   forces unrelated blackboard content into the explanation.

The quality pipeline (`lecture_annotator.quality_pipeline`) addresses each of
these, and `audit_notes` verifies the result before publication.

## Environment

Work from the `stream-polyglot` repository. Load its `.env` **exported** —
plain `source .env` leaves the variables invisible to child processes:

```bash
cd stream-polyglot
set -a && source .env && set +a
```

Requirements:

| Component | Purpose |
|-----------|---------|
| `faster-whisper` | local ASR (large-v3 weights come from the Hugging Face cache) |
| `yt-dlp` | download; often installed outside the project venv |
| `ffmpeg`, `ffprobe` | audio extraction and frame cutting |
| an OpenAI-compatible LLM gateway | segmentation and annotation |
| optional: an m4t ASR service | VAD-based sentence-level transcription |

The gateway model names, the ASR service URL, cookies and proxy settings are
local configuration — see `doc.local.md`.

## Pipeline

```bash
# 1) Download (proxy/cookies/POT token service as configured in doc.local.md)
yt-dlp -f "bestvideo[height<=720]+bestaudio/best[height<=720]" \
  --merge-output-format mp4 \
  -o "output/yt-<ID>/%(title)s.%(ext)s" "https://www.youtube.com/watch?v=<ID>"

# 2) Audio: 16 kHz mono WAV
ffmpeg -y -i output/yt-<ID>/*.mp4 -vn -acodec pcm_s16le -ar 16000 -ac 1 \
  output/yt-<ID>/audio.wav

# 3) Transcribe (see "ASR trade-off" below)

# 4) Strip ASR hallucinations — do this before segmenting, or the first
#    paragraph "explains" a subtitle credit line
python -m lecture_annotator.srt_clean "output/yt-<ID>/<name>.srt"

# 5) Segment + cut frames + annotate. Resumable: completed segments are cached.
python -m lecture_annotator.quality_pipeline \
  --output-dir output/yt-<ID> \
  --segment-model <text-model> --annotate-model <vision-model> \
  --url "https://www.youtube.com/watch?v=<ID>"

# 6) Quality gate — do not publish unless this reports ok: True
python -m lecture_annotator.audit_notes --output-dir output/yt-<ID>
```

Costs on one lecture: ASR 9–60 minutes depending on backend and contention,
segmentation about 20 s, annotation roughly 30 s per 4–8 minute segment.

## ASR trade-off

| | m4t (VAD, per fragment) | faster-whisper large-v3 |
|---|---|---|
| Speed | one request per speech fragment, tens of minutes per lecture | one pass over the whole file, minutes per lecture |
| Output | fragment boundaries, punctuation tends to appear | often **no punctuation** in Chinese |
| When to use | when sentence-level cuts are needed | default; segmentation then snaps to silence gaps |

Two cautions:

- Do not run two whisper jobs on one GPU. Measured throughput collapsed when two
  transcriptions shared the device; the single-job timing in `doc.local.md` is
  the one to plan with.
- Whisper invents boilerplate over long silence — most visibly a subtitle-credit
  line repeated for minutes at the start of a video. `srt_clean.py` removes
  known phrases, lines with no letters, and **immediately repeated** long lines.
  The repeat rule must require adjacency *and* length ≥8 characters: short
  genuine interjections recur hundreds of times across a lecture but never
  consecutively.

A further trap: the cleaner keeps a `*.raw.srt` backup, and that name sorts
before `*.srt`, so a naive `glob("*.srt")[0]` silently segments the uncleaned
file. Both `quality_pipeline` and `annotate_quality` exclude `.raw.srt`
explicitly; keep that exclusion in any new entry point.

## Segmentation: sentence boundaries, exact tiling

`segment_transcript` asks the LLM for 3–10 minute topical segments.
`annotate_quality._snap_boundaries` then moves every internal boundary to:

1. the nearest subtitle ending with sentence-final punctuation (within ±4
   subtitles), or
2. when the ASR produced no punctuation, the largest silence gap ≥0.8 s in that
   window.

It then asserts `seg[i+1].start_index == seg[i].end_index + 1`, that the first
segment starts at 1 and the last ends at n. That assertion is the evidence that
paragraphs neither overlap nor lose content; the old pipeline had no such check.

## Annotation: concept ledger and time-grounded frames

- **Concept ledger.** Each segment returns
  `{"annotation_md": ..., "concepts": [...]}`. The accumulated `concepts` are
  fed forward as the list of already-explained material, replacing the old
  truncated-annotation context. This is what stops repeated definitions.
- **Frames.** Three frames are cut inside each segment at 22% / 55% / 85% of its
  duration, at least 10 s from either end, skipping near-black frames
  (mean luma < 18) and near-duplicates (64×36 thumbnail mean absolute
  difference < 2.0).
- **Grounding.** Each image is sent **interleaved with a text line** giving its
  timestamp, its position in the segment, and the subtitles spoken at that
  moment. The prompt explicitly permits "the screenshot still shows the
  previous section's board" instead of forcing a connection.
- **Reply shape.** Some gateways return a doubly encoded object
  (`{"annotation_md": "{\\"annotation_md\\": …}"}`); `_extract_json` unwraps up
  to four layers, and an empty `annotation_md` is retried.

## Deduplication and the quality gate

- `dedupe_against_previous` compares **sentences** against the previous
  annotations (the earlier version compared whole documents to single sentences
  and never matched), at 0.88 similarity.
- `audit_notes` checks segment tiling and duration (90–900 s), near-duplicate
  sentences between neighbours, and for every frame: inside its segment, present
  on disk, with subtitle context. It also fails on a `⚠️ 注解失败` marker.
- The audit only counts sentences with at least eight CJK characters. Stripping
  LaTeX makes distinct formulas look identical, which produced a false duplicate
  report on a formula-only line.

## Repairing a single segment

When one segment's reply is empty, truncated or malformed, re-run only that
segment instead of the whole lecture:

```bash
python scripts.local/repair_segments.py output/yt-<ID> <segment> [<segment> ...]
```

Pass the annotation model explicitly when the environment default is out of
date; a stale default fails with a model-not-found error.

## Publishing

```bash
cd lecture-annotation

# 1. The H1 must read "<course name> 第N讲": prepare_docs sorts on 第N[讲课]
#    and groups by title prefix.
sed -i '1s/.*/# <course name> 第N讲/' lectures/yt-<ID>/lecture_notes.md

# 2. Register the course in scripts/prepare_docs.py COURSE_SERIES.
#    The key must match the opening characters of the H1 exactly.

# 3. Tutor anchors, then site generation
python3 scripts/mark_tutor_sections.py lectures/yt-<ID> --apply
python3 scripts/prepare_docs.py

# 4. Commit and push (no Co-Authored-By line)
git add -A && git commit -m "feat: add <course> 第N讲 (<lecturer>)" && git push origin main

# 5. After deployment, verify the rendered page
curl -s "https://<site>/lectures/yt-<ID>/lecture_notes/" | grep -c "段落 "
```

Publication is complete only when the **rendered live page** shows the new
title, the expected number of paragraphs and images, and rendered formulas. If
formulas break, check `preprocess_docs_math` (`$$…$$` → `\[…\]`) and
`_escape_pipe_in_math`.
