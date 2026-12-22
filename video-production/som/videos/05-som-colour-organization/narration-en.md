# English narration script — Colour Organization with a Two-Dimensional SOM

Independent script for future voice-over recording. Not a transcription of the on-screen text or the subtitles. Organized by scene id; times match the silent video.

## `title` (0:00–0:07)

Our last example changes the feature space, not the algorithm. Each observation is an RGB colour with three numbers, while the map is still a two-dimensional grid. The goal is to see how neighbourhood organization behaves when the data live in three dimensions.

## `rgb` (0:07–0:35)

A colour is written as x equals R, G, B, with each component between zero and one. So the feature space is a unit cube. In the notebook, five hundred samples are drawn uniformly from that cube with seed four. The map is twelve by twelve, giving one hundred forty-four prototypes, and each prototype is also an RGB vector. There are no colour names and no desired arrangement.

## `initial` (0:35–0:57)

Here is the initial map, C-zero. Every cell shows the RGB vector of its prototype as a colour. Because the prototypes start at random, neighbouring cells have unrelated colours and the grid looks noisy. The scatter on the right shows the same one hundred forty-four prototypes inside the RGB cube. The algorithm receives only distances in this cube.

## `learning` (0:57–1:27)

Training uses the same hard-radius online function as in the V example, with one difference: now each feature vector has three components instead of two. For a sampled colour x, the BMU is the closest prototype in RGB space. Then every cell inside radius r moves toward x with learning rate epsilon. The left grid shows the actual state before and after real updates, while epsilon and r decrease from one and six cells to nearly zero.

## `evolution` (1:27–2:01)

Watch the whole run. Early on, with a large radius, large groups of cells change together and broad colour regions begin to form. As the radius shrinks, the boundaries become smoother and finer. Similar colours gradually sit in neighbouring cells, without anyone telling the map which colours belong together. This order comes from RGB distances and the map neighbourhood together.

## `final` (2:01–2:31)

This is the final map, reshaped from one hundred forty-four RGB vectors into twelve by twelve cells. Each square is exactly the prototype vector stored in the Python result, and the displayed sample cells show those real numeric values. Notice that some colours are repeated or similar: a two-dimensional sheet cannot preserve all distances of the three-dimensional RGB cube exactly. The map is an organized display, not a lossless copy of the cube.

## `python` (2:31–3:07)

The concise code follows the same function. Q equals twelve defines the map size. A seeded generator produces the five hundred colours and the random initial prototypes. The call to som trains the map with thirty epochs and initial radius six. Finally, reshape turns the one hundred forty-four weight rows into a twelve by twelve by three image array, and imshow with nearest interpolation shows the exact colour of each cell without blending.

## `wrap` (3:07–3:19)

So the colour experiment shows the same SOM mechanism in a three-dimensional feature space. The grid is two-dimensional, prototype vectors are three-dimensional, and neighbourhood cooperation produces a readable colour organization with inevitable distortion.

