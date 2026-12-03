---
name: lecture-annotation
description: "把课程视频（YouTube 或本地 mp4）做成发布到 lecture-annotation 站点的中文注解笔记。覆盖下载、ASR、分段、截图、LLM 注解、质检与发布全流程，并包含针对‘段落重叠/重复讲解/截图与字幕错配’的修正做法。Use when: 要给某门课做讲义、批量处理播放列表，或修复已发布讲义的段落与截图问题。"
---

# 课程注记（lecture-annotation）

把一节课变成 `lectures/yt-<VIDEO_ID>/lecture_notes.md` + `frames/`，再发布到本站。
本文是 2026-12-03 用「自守形式的解析理论」前三讲（黄炳荣）跑通后总结的版本。

## 为什么不用旧流程直接跑

旧流程（`lecture_annotator.pipeline` 的默认注解）有三个反复出现的问题：

1. **段落划分**按字幕间隙切分，常在句子中间断开，相邻段落互相包含对方的内容。
2. **重复讲解**：注解 prompt 只喂上一段的 300 字截断，模型看不到“已经讲过什么”，于是每段都重新定义概念。
3. **截图错配**：段落起点截图常常还是上一节的板书，模型被要求“描述截图”就把无关内容硬塞进讲解。

新流程（`lecture_annotator.quality_pipeline`）逐条修正，并在最后用 `audit_notes` 验证。

## 环境

```bash
cd /home/camus/work/stream-polyglot
set -a && source .env && set +a     # 必须 source -a，否则子进程拿不到 LLM_*
PROXY=http://localhost:1091
```

| 依赖 | 说明 |
|------|------|
| `faster-whisper` + `opencc-python-reimplemented` | 2026-12-03 安装；large-v3 权重已在 HF 缓存 |
| yt-dlp | 系统 `~/.local/bin/yt-dlp`，项目 venv 内没有 |
| ffmpeg / ffprobe | 切音频、抽帧 |
| m4t | `http://localhost:8001`；`./env/bin/python server.py` 启动，日志 `/tmp/m4t_server.log` |

**模型现状（2026-12-03）**：`pa/gpt-5.4` 与 `moonshotai/kimi-k2.5` 已 404。可用：

- 分段：`gpt-6.1-sol`
- 注解（多模态）：`claude-opus-5-5`、`gpt-6.1-sol`
- `google/gemini-4-carbon-agy` 返回空串，别用

## 一键流程

```bash
# 1) 下载（代理 + cookies + POT 服务；不要加 --remote-components ejs:github）
yt-dlp --proxy $PROXY --cookies ~/.config/yt-dlp/cookies.txt \
  --extractor-arg youtubepot-bgutilhttp:base_url=http://localhost:4416 \
  -f "bestvideo[height<=720]+bestaudio/best[height<=720]" --merge-output-format mp4 \
  -o "output/yt-<ID>/%(title)s.%(ext)s" "https://www.youtube.com/watch?v=<ID>"

# 2) 音频
ffmpeg -y -i output/yt-<ID>/*.mp4 -vn -acodec pcm_s16le -ar 16000 -ac 1 output/yt-<ID>/audio.wav

# 3) 转录（见下一节的速度取舍）
env/bin/python scripts.local/whisper_one.py output/yt-<ID>        # 或走 m4t

# 4) 清理 ASR 幻觉（必须先做，否则第一段注解讲的是字幕署名）
env/bin/python -m lecture_annotator.srt_clean "output/yt-<ID>/<name>.srt"

# 5) 分段 + 抽帧 + 注解（可重复运行，state 会续跑）
env/bin/python -m lecture_annotator.quality_pipeline \
  --output-dir output/yt-<ID> \
  --segment-model gpt-6.1-sol --annotate-model claude-opus-5-5 \
  --url "https://www.youtube.com/watch?v=<ID>"

# 6) 质检（必须 ok=True 再发布）
env/bin/python -m lecture_annotator.audit_notes --output-dir output/yt-<ID>
```

单讲耗时：ASR 9–37 min（取决于 GPU 竞争），分段 ~20 s，注解 10 段 × ~30 s。

## ASR 取舍

| | m4t（VAD 逐句） | faster-whisper large-v3 |
|---|---|---|
| 速度 | 每段 ~3.6 s，约 45–60 min/讲 | 无竞争 ~9 min/讲；与另一路 whisper 并行时约 37 min/讲 |
| 产出 | 有断句、有标点倾向 | 简体中文，**常常没有标点** |
| 建议 | 只在需要句级切分时用 | 默认用它；分段改按静音间隙吸附 |

**不要在 3090 上同时跑两路 whisper**：实测单路 8.8 s 跑完的 57 min 音频，并行两路后各要 ~37 min。

**Whisper 幻觉**：视频开头的静音段会被写成 `由 Amara.org 社群提供的字幕`（第一讲有 22 条，占前 5 分钟）。
`srt_clean.py` 删除已知套话、无字母行、以及**连续重复**的长句。注意循环判据必须限制为“紧邻重复 + 长度 ≥ 8”，
否则会把课上真实的 `对吧`（117 次）当成循环删掉。

**`.raw.srt` 备份会污染 `*.srt` 通配**：`*.raw.srt` 排序在 `*.srt` 之前，`quality_pipeline` 必须显式排除，
否则清理后的 SRT 没被使用，分段索引与注解文本对不上。

## 分段：句边界 + 严丝合缝

`segment_transcript` 让 LLM 按主题切 3–10 分钟，`annotate_quality._snap_boundaries` 再把每个边界吸附到：

1. 附近 ±4 条字幕内**以句末标点结尾**的字幕；
2. 没有标点时，吸附到窗口内**最大的静音间隙**（≥0.8 s）。

随后断言 `seg[i+1].start_index == seg[i].end_index + 1`，首段从 1 开始、末段到 n 结束。
这条断言就是“段落不重叠、不遗漏”的证据；旧流程缺的正是它。

## 注解：概念账本 + 时间锚定的截图

- **概念账本**：每段返回 `{"annotation_md": ..., "concepts": [...]}`，`concepts` 累积后作为下一段的“已讲解清单”喂回去。
  替换旧的“上一段注解前 300 字”，这是消除重复讲解的关键。
- **截图与字幕对齐**：每段在段内 22% / 55% / 85% 处切三帧（避开段首过渡画面，距段尾至少 10 s），
  丢弃近黑帧与近似重复帧（64×36 缩略图 MAD < 2.0）。发给模型时，每张图**前面紧跟一行**
  `截图 i（时间，段内进度），当时字幕：…`，图片与文字交错发送。
- prompt 里明确要求：截图与这段话无关时写“截图此时仍是上一节的板书”，不许强行关联。
- 模型返回偶尔是**双层 JSON**（`{"annotation_md": "{\"annotation_md\":…}"}`），`_extract_json` 最多解四层；
  首次返回空 `annotation_md` 时会自动重试（第二讲第 2 段就触发过一次）。

## 去重与质检

- `dedupe_against_previous` 按**句子**比较（旧实现拿整篇文档比单句，永远不会命中），阈值 0.88。
- `audit_notes` 检查：分段 tiling、时长 90–900 s、相邻段落近重复句、每帧是否在段内/是否有字幕上下文/是否落盘、
  文档是否有 `⚠️ 注解失败`。**`ok: True` 才发布。**
- 质检脚本只统计含 ≥8 个汉字的句子：纯公式行去 LaTeX 后会互相“撞车”，曾产生一次假重复（`-fgammaz=…`）。

## 修复单段

某段回复损坏（空、双层 JSON、被截断）时，不必整篇重跑：

```bash
LLM_MODEL=claude-opus-5-5 env/bin/python scripts.local/repair_segments.py output/yt-<ID> <段号> [...]
```

> 注意 `LLM_MODEL` 必须显式给：容器里的 `.env` 仍写着已下线的 `moonshotai/kimi-k2.5`。

## 发布

```bash
cd /home/camus/work/lecture-annotation
# 1. 标题必须是「课程名 第N讲」，prepare_docs 靠 第N[讲课] 排序、靠前缀分系列
sed -i '1s/.*/# 自守形式的解析理论 第1讲/' lectures/yt-<ID>/lecture_notes.md

# 2. 系列登记（前缀必须与 H1 开头完全一致）
#    scripts/prepare_docs.py: COURSE_SERIES["自守形式的解析理论"] = "自守形式的解析理论-黄炳荣"

# 3. Tutor 锚点 + 站点生成
python3 scripts/mark_tutor_sections.py lectures/yt-<ID> --apply
python3 scripts/prepare_docs.py

# 4. 提交推送（不要写 Co-Authored-By）
git add -A && git commit -m "feat: add <课程> 第N讲 (<讲者>)" && git push origin main

# 5. 等 Actions 完成，再核对线上页面
gh run list --limit 3
curl -s https://k-l-lambda.github.io/lecture-annotation/lectures/yt-<ID>/lecture_notes/ | grep -c "段落 "
```

发布完成的判据是**线上渲染页**出现新标题、段落数与图片数正确，而不是本地文件存在。
公式渲染出错优先查 `preprocess_docs_math`（`$$…$$` → `\[…\]`）与 `_escape_pipe_in_math`。
