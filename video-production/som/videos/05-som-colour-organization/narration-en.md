# English narration script — Video 5: Colour Organization with a Two-Dimensional SOM

- **Video:** 5
- **Title:** Colour Organization with a Two-Dimensional SOM
- **Language:** English
- **Total duration:** 3:19 (199 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — Colour Organization with a Two-Dimensional SOM

**Approx. time:** 0:00–0:07 (0–7 s, 7 s)

Our last example changes the feature space, not the algorithm. Each observation is an RGB colour with three numbers, while the map is still a two-dimensional grid. The goal is to see how neighbourhood organization behaves when the data live in three dimensions.

## Scene 2 — `rgb` — RGB data in 3-D feature space

**Approx. time:** 0:07–0:35 (7–35 s, 28 s)

A colour is written as x equals R, G, B, with each component between zero and one. So the feature space is a unit cube. In this example, we generate 500 RGB color samples uniformly from the unit cube. The map is twelve by twelve, giving one hundred forty-four prototypes, and each prototype is also an RGB vector. There are no colour names and no desired arrangement.

## Scene 3 — `initial` — Initial map: random colours

**Approx. time:** 0:35–0:57 (35–57 s, 22 s)

Here is the initial map, C-zero. Every cell shows the RGB vector of its prototype as a colour. Because the prototypes start at random, neighbouring cells have unrelated colours and the grid looks noisy. The scatter on the right shows the same one hundred forty-four prototypes inside the RGB cube. The algorithm receives only distances in this cube.

## Scene 4 — `learning` — Learning on the colour map

**Approx. time:** 0:57–1:27 (57–87 s, 30 s)

Training uses the same hard-radius online function as in the V example, with one difference: now each feature vector has three components instead of two. For a sampled colour x, the BMU is the closest prototype in RGB space. Then every cell inside radius r moves toward x with learning rate epsilon. The left grid shows the actual state before and after real updates, while epsilon and r decrease from one and six cells to nearly zero.

## Scene 5 — `evolution` — Training evolution

**Approx. time:** 1:27–2:01 (87–121 s, 34 s)

Watch the whole run. Early on, with a large radius, large groups of cells change together and broad colour regions begin to form. As the radius shrinks, the boundaries become smoother and finer. Similar colours gradually sit in neighbouring cells, without anyone telling the map which colours belong together. This order comes from RGB distances and the map neighbourhood together.

## Scene 6 — `final` — Final map = actual Python output

**Approx. time:** 2:01–2:31 (121–151 s, 30 s)

This is the final map, reshaped from one hundred forty-four RGB vectors into twelve by twelve cells. Each square is exactly the prototype vector stored in the Python result, and the displayed sample cells show those real numeric values. Notice that some colours are repeated or similar: a two-dimensional sheet cannot preserve all distances of the three-dimensional RGB cube exactly. The map is an organized display, not a lossless copy of the cube.

## Scene 7 — `python` — Concise Python walkthrough

**Approx. time:** 2:31–3:07 (151–187 s, 36 s)

The concise code follows the same function. Q equals twelve defines the map size. Random draws supply the 500 colours and the random initial prototypes. The call to som trains the map with thirty epochs and initial radius six. Finally, reshape turns the one hundred forty-four weight rows into a twelve by twelve by three image array, and imshow with nearest interpolation shows the exact colour of each cell without blending.

## Scene 8 — `wrap` — Summary

**Approx. time:** 3:07–3:19 (187–199 s, 12 s)

So the colour experiment shows the same SOM mechanism in a three-dimensional feature space. The grid is two-dimensional, prototype vectors are three-dimensional, and neighbourhood cooperation produces a readable colour organization with inevitable distortion.

