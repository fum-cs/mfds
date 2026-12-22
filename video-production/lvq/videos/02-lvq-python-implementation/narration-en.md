# English narration script — Video 2: LVQ Python Implementation

- **Video:** 2
- **Title:** LVQ Python Implementation
- **Language:** English
- **Total duration:** 3:00 (180 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — LVQ Python Implementation

**Approx. time:** 0:00–0:06 (0–6 s, 6 s)

In this video we walk through the Python implementation of LVQ1 and connect each mathematical step to executable code.

## Scene 2 — `setup` — Setup: data and standardization

**Approx. time:** 0:06–0:30 (6–30 s, 24 s)

First we create the data: three classes, two features, one hundred points per class, with ten cluster centres per class and Gaussian noise. Features are standardized using training statistics only.

## Scene 3 — `ncm-code` — NCM prototype computation

**Approx. time:** 0:30–0:55 (30–55 s, 25 s)

Nearest Class Mean computes one arithmetic mean per class. It is the simplest baseline and gives three prototypes.

## Scene 4 — `kmeans-code` — K-means prototypes

**Approx. time:** 0:55–1:20 (55–80 s, 25 s)

K-means runs separately within each class, giving R centres per class. Labels split the data; K-means itself is unsupervised.

## Scene 5 — `lvq-code` — LVQ1 update loop

**Approx. time:** 1:20–1:50 (80–110 s, 30 s)

LVQ1 is online: for each observation, find the nearest prototype. If labels agree, attract; if they disagree, repel. The learning rate decays as epsilon-zero over one plus epoch.

## Scene 6 — `predict-code` — Prediction function

**Approx. time:** 1:50–2:10 (110–130 s, 20 s)

Prediction uses squared Euclidean distance to all prototypes and returns the class label of the argmin.

## Scene 7 — `training-run` — Training run

**Approx. time:** 2:10–2:35 (130–155 s, 25 s)

Starting from K-means positions, LVQ adapts prototypes over one hundred fifty epochs. Prototypes move away from boundaries.

## Scene 8 — `results` — Results and errors

**Approx. time:** 2:35–2:55 (155–175 s, 20 s)

Training and test errors for NCM, K-means, and LVQ1 are compared. The median gap to the nearest enemy prototype grows after LVQ.

## Scene 9 — `summary` — Summary

**Approx. time:** 2:55–3:00 (175–180 s, 5 s)

The pipeline is reproducible: data, NCM, K-means, LVQ1, and prediction are all in one script with fixed seeds.

