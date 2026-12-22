# English narration script — SOM Fundamentals and the V-Shaped Example

Independent script for future voice-over recording. Not a transcription of the on-screen text or the subtitles. Organized by scene id; times match the silent video.

## `title` (0:00–0:07)

Self-organizing maps are unsupervised models that arrange prototypes on a fixed, low-dimensional grid. In this video we build the model step by step and then watch a one-dimensional chain organize a V-shaped cloud.

## `model` (0:07–0:33)

There are two spaces to keep apart. Map space is a fixed grid of cells; its integer coordinates never move. Feature space is the data space, where each cell owns a prototype vector that does move. Every cell sees the whole input vector, and the grid decides which units are neighbours.

## `bmu` (0:33–0:55)

For one observation x, we measure the distance from x to every prototype in feature space. The prototype with the smallest distance wins the competition. We call its cell the best-matching unit, or BMU, and write j-star equals arg-min over k of the distance from x to m-k.

## `update` (0:55–1:29)

Now only the winner and its neighbours on the map move. The learning rate epsilon sets the size of the step, and the neighbourhood function h decides how much each map neighbour moves. With a hard-radius neighbourhood, h equals one inside radius r and zero outside. Every selected prototype moves toward x by the same rule: old position plus epsilon times the gap between x and the old position.

## `schedules` (1:29–1:47)

Both controls shrink during training. Epsilon goes linearly from one to zero. The radius starts at R-zero and falls linearly. Early on, a large radius lets many cells share each observation and builds global order. Late in training, the radius falls below one grid step, so mainly local refinement remains.

## `v-data` (1:47–2:11)

Here is the first example. We generate one hundred fifty points around an upright V. For each point, u is the height along an arm and side chooses the left or right arm. Small Gaussian noise widens the two arms. The vertex is at the bottom, and the arms open upward. The algorithm receives no arm labels.

## `v-setup` (2:11–2:35)

The map is a chain of twenty nodes, with map coordinates zero to nineteen. The initial prototypes form a horizontal segment from x-one equals zero to one at x-two equals zero. Notice that map order and feature-space position are independent: the grid order stays fixed while the chain is free to bend.

## `v-step` (2:35–3:07)

Take one real update from the run, using the notebook's random seed three. A random observation x is selected. The nearest chain node is the BMU. With radius r at this moment, the winner and the chain nodes within map distance r are updated toward x. The winner moves most, while nodes outside the radius stay fixed.

## `v-training` (3:07–3:47)

Repeating this small update bends the chain toward the data. Broad early updates open the chain into two branches. As the radius shrinks, the branches settle onto the two arms. Nodes that are neighbours along the chain tend to stay close in feature space, but this is a tendency, not a guarantee.

## `v-result` (3:47–4:11)

The three panels compare the initial, middle, and final chain from the actual training run. The chain now follows the V, while its node order is kept. It also stretches and keeps a short folded bridge near the vertex. That distortion is real SOM behaviour: the map can stretch, compress, or fold, so topology is encouraged rather than guaranteed.

