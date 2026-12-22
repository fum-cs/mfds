# English narration script — Video 3: Two-Dimensional SOM and the Gaussian Neighbourhood

- **Video:** 3
- **Title:** Two-Dimensional SOM and the Gaussian Neighbourhood
- **Language:** English
- **Total duration:** 3:37 (217 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — Two-Dimensional SOM and the Gaussian Neighbourhood

**Approx. time:** 0:00–0:07 (0–7 s, 7 s)

In the second example, the map itself is two-dimensional: a five by five grid of twenty-five prototypes. The observations are two hundred twenty points spread across a square. The key new idea is the neighbourhood function.

## Scene 2 — `model2d` — A 2-D map over a 2-D cloud

**Approx. time:** 0:07–0:33 (7–33 s, 26 s)

Map space is now a five by five grid with fixed integer coordinates from zero to four in each direction. Every grid cell owns a prototype in the two-dimensional feature space. Initially the twenty-five prototypes form a regular mesh over the central part of the square, built from five evenly spaced values from zero point four to zero point six in each direction. Map neighbours are cells one grid step apart; those connections stay fixed forever.

## Scene 3 — `gaussian` — Gaussian neighbourhood

**Approx. time:** 0:33–1:07 (33–67 s, 34 s)

Here the update uses a Gaussian neighbourhood. For a winner at map coordinate r-c and another cell at r-j, the weight is exp of minus the squared map distance divided by two sigma squared. At the winner the weight is one, and it decays smoothly with grid distance. There is no hard cutoff. Compare this with the hard-radius rule, where every cell inside the radius gets the same weight one and cells outside get zero. The Gaussian update multiplies the learning rate alpha and the weight h, so distant cells still move a little rather than all or nothing.

## Scene 4 — `gauss_sched` — Learning rate and neighbourhood width

**Approx. time:** 1:07–1:29 (67–89 s, 22 s)

Two schedules control the process. Alpha starts at zero point thirty-five and ends at zero point zero four. Sigma starts at two point five cells and ends at zero point thirty-five. Both interpolate linearly with progress, which is t divided by total minus one. Early on, sigma is broad enough to coordinate distant grid cells; late in training, sigma is below one cell, so each observation mainly refines its local neighbourhood.

## Scene 5 — `mesh_data` — The mesh experiment

**Approx. time:** 1:29–1:55 (89–115 s, 26 s)

Here is the actual dataset: two hundred twenty uniform points in the unit square. The map coordinates are a five by five row-major grid with twenty-five rows. The initial prototypes are built from a linspace of five values between zero point four and zero point six, repeated for the two coordinates. Training uses thirty-five epochs and seven thousand seven hundred online updates. Because the initial mesh covers only the small central square, the expansion over the full square is easy to see.

## Scene 6 — `mesh_step` — One Gaussian update

**Approx. time:** 1:55–2:29 (115–149 s, 34 s)

Watch one real update. A point x is sampled. The BMU is the prototype closest to x in feature space. The right panel shows the Gaussian weights over the five by five grid for the current sigma: brightest at the winner, fading smoothly outward. Every cell moves toward x, scaled by alpha times its own weight. Unlike the hard-radius case, the whole grid receives a small update.

## Scene 7 — `mesh_training` — Training the mesh

**Approx. time:** 2:29–3:13 (149–193 s, 44 s)

During training, the mesh expands from the small central square toward the edges of the data cloud and bends to follow it. Grid lines remain connected in the same order, but their lengths and angles change. The schedules shrink the plasticity: broad movements happen first, and later steps make smaller local corrections.

## Scene 8 — `mesh_result` — Result: initial · after epoch 18 · final

**Approx. time:** 3:13–3:37 (193–217 s, 24 s)

The three panels show the initial mesh, the state after epoch eighteen, and the final mesh. The result covers the square while keeping the grid connectivity. This is neighbourhood cooperation at work, not a guarantee of a distortion-free map: the mesh can still stretch and shear where the data pull it.

