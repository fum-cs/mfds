"""Single source for the two LVQ v1 videos.

Each video is defined in scripts/video_data/vN.py: English slide text, Persian
subtitle cues and timing, English and Persian narration scripts, and publication
metadata. build_subs.py turns this into SRT files, subtitle PNGs, timing JSON,
readable scripts, narration files and metadata Markdown.
"""
from video_data.v1 import VIDEO as V1
from video_data.v2 import VIDEO as V2

VIDEOS = [V1, V2]
