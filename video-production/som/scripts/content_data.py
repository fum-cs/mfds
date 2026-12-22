"""Single source for the five SOM v2 videos.

Each video is defined in scripts/video_data/vN.py: English slide text, Persian
subtitle cues and timing, English and Persian narration scripts, and YouTube /
Aparat publication metadata. build_subs.py turns this into SRT files, subtitle
PNGs, timing JSON, readable scripts, narration files and metadata Markdown.
"""
from video_data.v1 import VIDEO as V1
from video_data.v2 import VIDEO as V2
from video_data.v3 import VIDEO as V3
from video_data.v4 import VIDEO as V4
from video_data.v5 import VIDEO as V5

VIDEOS = [V1, V2, V3, V4, V5]
