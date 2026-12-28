# Educational video production

This directory holds source materials and production guidance for MFDS instructional clips.

## Structure

- `kernel-methods/`, `kernel-kmeans/`, `kernel-regression/`: three English instructional videos on Kernel Methods (feature maps and the kernel trick, Kernel K-means, Kernel Ridge Regression). Source scripts and Remotion composition; rendered MP4s live in the local production workspace.

- `prompts/CHATGPT_SYSTEM_PROMPT.md`: persistent standards for ChatGPT-assisted instructional design, scripting, and quality control.
- `agent-requests/`: task briefs and hand-off documents for the local production agent. Place completed reports and requested deliverables here under descriptive filenames.
- `som/`: source, metadata, narration scripts, subtitles and thumbnails for the five-video SOM series (see `som/README.md`).
- `som/scripts/`: version-controlled source scripts for the SOM clip pipeline.
- `som/videos/<slug>/`: per-video English/Persian narration scripts, Persian SRT, publication metadata and thumbnail.

## Source-of-truth policy

Edit authoritative source files, not generated outputs. In the SOM pipeline, `content_data.py` is the source for clip text and subtitle cues; rebuild generated subtitle assets using the documented script. Inspect the pipeline before changing its behaviour.

Rendered MP4s, temporary frames, contact sheets, caches, and large intermediate assets should remain in the local production workspace unless the instructor explicitly requests that they be committed.

For each new clip topic, add a topic directory with a short README documenting prerequisites, commands, inputs, outputs, and validation steps. Keep prompts and agent reports separate from executable production code.
