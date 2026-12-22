# English narration script — Video 2: Python Implementation of the V-Shaped SOM

- **Video:** 2
- **Title:** Python Implementation of the V-Shaped SOM
- **Language:** English
- **Total duration:** 3:35 (215 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — Python Implementation of the V-Shaped SOM

**Approx. time:** 0:00–0:07 (0–7 s, 7 s)

In this video, we open the Python implementation of the one-dimensional SOM and connect each mathematical step to an executable line of code. The example uses one hundred fifty observations arranged around an upright V and a map made of eleven prototypes in a single chain.

## Scene 2 — `setup` — Data generation

**Approx. time:** 0:07–0:39 (7–39 s, 32 s)

First we create the data. One hundred fifty observations form an upright V: u is the height along an arm, side selects the left or right arm, and small Gaussian noise widens the two arms. The array Xv stores the resulting points. The next lines set n_nodes to eleven, build node_v as the fixed one-dimensional map coordinates, and build M0_v as eleven initial prototypes on a horizontal line at height zero point five. This height is easy to miss, so look at the plot: the initial chain lies at x-two equals zero point five, not on the horizontal axis.

## Scene 3 — `initial` — The objects in the code: Xv, M0_v, node_v

**Approx. time:** 0:39–1:05 (39–65 s, 26 s)

Slide three makes a key distinction. Xv contains observed data points in the two-dimensional feature space. M0_v contains the initial prototype vectors in that same two-dimensional feature space. They are not two different spaces; they are two different objects drawn in one feature plot, with the green dots for Xv and the orange chain for M0_v. In contrast, node_v stores fixed one-dimensional map coordinates. It defines the order and the neighbourhood connections along the chain, and it never moves during training. M0_v is the array whose positions are updated.

## Scene 4 — `function` — Function header and training loops

**Approx. time:** 1:05–1:33 (65–93 s, 28 s)

The function accepts X, M, epochs, R-zero, node, and an optional snapshots dictionary. It works on a copy of M, so the original array M0_v stays available for comparison. It computes total as epochs times the number of observations, which here is forty times one hundred fifty, or six thousand updates. Two nested loops walk through the epochs and through the samples in each epoch.

## Scene 5 — `bmu` — Pick a sample, find the BMU

**Approx. time:** 1:33–1:59 (93–119 s, 26 s)

Inside the loop, one random observation is drawn. Then NumPy subtracts x from every row of M, squares the result, sums across the two features, and picks the smallest value with argmin. That single line is exactly j-star equals arg-min of the squared Euclidean distance from x to the prototypes. The winner index j is the row of the closest prototype in feature space.

## Scene 6 — `schedules_mask` — Schedules and the neighbourhood mask

**Approx. time:** 1:59–2:33 (119–153 s, 34 s)

Next come the schedules. Epsilon is one minus t over total. The radius is R-zero times one minus t over total minus one. The denominator total minus one makes the radius reach zero exactly on the last update. The mask compares squared map distances to the BMU with r squared, so every node within map distance r gets True. On a chain, the selected nodes form one interval around the winner.

## Scene 7 — `update` — Updating the selected weights

**Approx. time:** 2:33–3:01 (153–181 s, 28 s)

Only the True rows are changed. The indexed line adds epsilon times x minus the old weight to each selected row, which is exactly the hard-radius update equation. Nodes outside the mask keep their weights. Then t increases by one and the next random sample follows. Because radius and learning rate both fall, early updates move many nodes while late updates refine small local groups.

## Scene 8 — `train_result` — Snapshots and the trained chain

**Approx. time:** 3:01–3:25 (181–205 s, 24 s)

After every epoch, the code can store a copy of the weights in the snapshots dictionary. The three panels show the initial chain, the state after epoch twenty, and the final chain from the actual run. The chain has bent into the V while keeping its node order. With this run, the curve is clean and there is no extra twist near the vertex.

## Scene 9 — `wrap` — Equation ↔ code

**Approx. time:** 3:25–3:35 (205–215 s, 10 s)

So the mapping is simple. The BMU is argmin over squared distances, the neighbourhood is a mask on map distance between node_v entries, and the update is one indexed NumPy operation. Every mathematical symbol from the model appears in one executable line.

