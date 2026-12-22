# English narration script — Video 1: SOM Fundamentals and the V-Shaped Example

- **Video:** 1
- **Title:** SOM Fundamentals and the V-Shaped Example
- **Language:** English
- **Total duration:** 4:49 (289 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — SOM Fundamentals and the V-Shaped Example

**Approx. time:** 0:00–0:07 (0–7 s, 7 s)

Self-organizing maps, or SOMs, are a powerful way to turn complex, high-dimensional observations into an ordered picture. In this video, we build the main ideas of the model, and then we follow a concrete example: a one-dimensional chain of prototypes that learns to organize an upright V-shaped data cloud.

## Scene 2 — `intro` — What is a Self-Organizing Map?

**Approx. time:** 0:07–0:29 (7–29 s, 22 s)

A self-organizing map is an unsupervised learning method. We give it observations without labels, and it finds structure on its own. The method was developed by Teuvo Kohonen in the early 1980s, and it is still valued for a simple reason: it organizes high-dimensional observations while trying to keep neighbouring units close in meaning. As a result, it is useful for exploratory data analysis, for organizing patterns, and for visualizing complex data sets.

## Scene 3 — `model` — Two spaces: map and feature

**Approx. time:** 0:29–0:55 (29–55 s, 26 s)

The model has two spaces, and it is worth keeping them separate. Map space is a fixed grid of cells. Its coordinates never move. Feature space is the space of the data; every grid cell owns a prototype vector there, and those vectors change during training. Neighbours are defined only by the grid, not by distance in the data space. Because the grid stays fixed while prototypes move, the map can stretch, compress or even fold; topology is encouraged, not guaranteed.

## Scene 4 — `bmu` — The Best-Matching Unit (BMU)

**Approx. time:** 0:55–1:17 (55–77 s, 22 s)

Learning starts with a single observation x. We compare x with every prototype in feature space and choose the closest one. That prototype's cell is the best-matching unit, or BMU. In symbols, j-star is the index that minimizes the distance between x and m-k. Notice that the distance is measured in feature space, not on the map grid.

## Scene 5 — `update` — Neighbourhood update

**Approx. time:** 1:17–1:51 (77–111 s, 34 s)

Once the winner is known, it moves toward x together with its map neighbours. The learning rate epsilon sets the step size, and the neighbourhood function h decides how strongly each grid neighbour follows. With a hard-radius neighbourhood, h is one for every cell within map distance r and zero outside. Every selected prototype uses the same rule: old position plus epsilon times the gap between x and the old position. The winner and nearby cells move; cells outside the radius stay fixed.

## Scene 6 — `schedules` — Learning rate and neighbourhood radius

**Approx. time:** 1:51–2:09 (111–129 s, 18 s)

Two controls decrease during training. The learning rate falls linearly from one to zero. The neighbourhood radius starts at R-zero and also falls linearly, reaching zero exactly on the last update. Early on, a large radius lets many cells learn from each observation and creates global order. Later, the radius becomes smaller than one grid step, so only local refinement remains.

## Scene 7 — `v-data` — The V-shaped data

**Approx. time:** 2:09–2:33 (129–153 s, 24 s)

Now to the first example. We generate one hundred fifty observations around an upright V. The vertex sits at the bottom and the two arms open upward. The variable u gives the height along an arm, and side chooses the left or right arm. Small Gaussian noise widens the two arms. The algorithm receives the points only; it is never told which arm a point belongs to.

## Scene 8 — `v-setup` — Map space vs feature space

**Approx. time:** 2:33–2:57 (153–177 s, 24 s)

The map is a one-dimensional chain of eleven nodes. The array node_v stores their fixed map coordinates, from zero to ten. The initial prototypes are stored in M0_v; they form a horizontal segment at height zero point five, from x equals minus zero point five to plus zero point five. This shows the difference between the two roles: node_v defines the fixed chain order, while M0_v contains the prototype positions that can bend and move in feature space.

## Scene 9 — `v-step` — One online update on the V

**Approx. time:** 2:57–3:29 (177–209 s, 32 s)

Here is one real update from training. A random observation x is drawn. The closest node in feature space becomes the BMU. With the current radius r, the winner and the chain nodes within map distance r are selected. Each selected node moves toward x by epsilon times the gap. The winner moves the most at this early step; nodes outside the radius keep their positions.

## Scene 10 — `v-training` — Training the chain

**Approx. time:** 3:29–4:09 (209–249 s, 40 s)

Repeating this small update bends the chain toward the data. Broad early updates open the chain into two branches. As the radius shrinks, each branch settles onto one arm of the V. Neighbouring nodes along the chain tend to remain close in feature space, because the map neighbourhood makes them cooperate. This is a tendency created by the algorithm, not a guarantee.

## Scene 11 — `v-result` — Result: initial · middle · final

**Approx. time:** 4:09–4:33 (249–273 s, 24 s)

The three panels compare the initial chain, the state after twenty epochs, and the final chain. The result follows the V closely and keeps the order of the eleven nodes; the chain stretches to cover the arms and bends sharply near the vertex. The map is still a one-dimensional chain: its order is fixed, while its shape in feature space is learned.

## Scene 12 — `v-compare` — Another run: a different random visit order

**Approx. time:** 4:33–4:49 (273–289 s, 16 s)

Finally, a short comparison. We run the same data and the same algorithm again, but the observations are visited in a different random order. The chain still follows the V and keeps its node order, yet near the vertex it twists and folds noticeably. This is not a different algorithm; it is the same SOM on a different random path. It reminds us that SOM encourages neighbourhood preservation but does not guarantee a distortion-free map.

