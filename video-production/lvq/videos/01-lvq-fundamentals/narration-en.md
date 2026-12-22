# English narration script — Video 1: LVQ Fundamentals: Prototype-Based Classification

- **Video:** 1
- **Title:** LVQ Fundamentals: Prototype-Based Classification
- **Language:** English
- **Total duration:** 3:20 (200 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — LVQ Fundamentals: Prototype-Based Classification

**Approx. time:** 0:00–0:08 (0–8 s, 8 s)

Learning Vector Quantization is a supervised classification method built on prototypes. In this first video we connect LVQ to the broader family of prototype-based methods: vector quantization, self-organizing maps, and nearest-centroid classification.

## Scene 2 — `motivation` — Why prototype-based classification?

**Approx. time:** 0:08–0:30 (8–30 s, 22 s)

The idea is simple: represent each class by a small set of labelled prototypes. A new observation is assigned the label of its nearest prototype. This compresses the training data into a few representative points and gives a fast, interpretable classifier.

## Scene 3 — `npc-rule` — Nearest-prototype classifier

**Approx. time:** 0:30–0:55 (30–55 s, 25 s)

Given K times R labelled prototypes, each with a class label, a point x is classified by the label of the prototype closest to it in feature space. This is the nearest-prototype rule. It is the common core of NCM, K-means prototypes, and LVQ.

## Scene 4 — `ncm` — Nearest Class Mean (NCM)

**Approx. time:** 0:55–1:20 (55–80 s, 25 s)

Nearest Class Mean uses one prototype per class, placed at the class mean. It is transparent and easy to interpret, but one point per class can be too crude when a class is multimodal or has an irregular shape.

## Scene 5 — `voronoi` — Voronoi cells and decision boundaries

**Approx. time:** 1:20–1:40 (80–100 s, 20 s)

Each prototype owns a Voronoi cell: the set of points closer to it than to any other prototype. A class region is the union of the cells with that label. The boundary is piecewise linear and is determined entirely by prototype locations.

## Scene 6 — `lvq-rules` — LVQ update rules

**Approx. time:** 1:40–2:10 (100–130 s, 30 s)

LVQ1 starts from labelled prototypes and updates them using the labels of individual observations. When the point and the nearest prototype share a class, the prototype moves toward the point. When they differ, it moves away. The learning rate decays to zero.

## Scene 7 — `single-step` — One LVQ update step

**Approx. time:** 2:10–2:35 (130–155 s, 25 s)

Here is one real LVQ update. A training point x is drawn, its nearest prototype becomes the winner, and that prototype moves toward or away from x depending on whether the labels agree. Only the winner moves in LVQ1.

## Scene 8 — `training` — Training evolution

**Approx. time:** 2:35–3:00 (155–180 s, 25 s)

Repeating this update moves prototypes away from decision boundaries and away from competing-class prototypes. The median distance to the nearest enemy prototype grows, which is the effect LVQ is designed to produce.

## Scene 9 — `comparison` — Comparison: NCM vs K-means vs LVQ

**Approx. time:** 3:00–3:15 (180–195 s, 15 s)

On the 3-class mixture problem, NCM, K-means with five prototypes per class, and LVQ1 are compared by training and test error. LVQ is not guaranteed to improve every split; the test error is the honest check.

## Scene 10 — `summary` — Summary

**Approx. time:** 3:15–3:20 (195–200 s, 5 s)

LVQ is supervised and label-aware. It builds on the prototype representation shared by VQ and SOM, but unlike SOM it uses no grid or neighbourhood cooperation, and unlike VQ it uses labels. K-means is a useful initialisation, not a required step.

