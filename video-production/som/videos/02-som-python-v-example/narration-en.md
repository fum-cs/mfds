# English narration script — Python Implementation of the V-Shaped SOM

Independent script for future voice-over recording. Not a transcription of the on-screen text or the subtitles. Organized by scene id; times match the silent video.

## `title` (0:00–0:07)

Now we take the equations apart and match each one to a line of Python. We will use the one-dimensional chain and the V-shaped data from the course notebook, so every number on screen comes from the exact code.

## `setup` (0:07–0:39)

First we generate the data. A seeded generator with seed two produces u, side, and the Gaussian noise. Then X-v stacks side times u and u. The next lines define twenty map nodes and twenty initial weights. The map coordinates are integer pairs along a line, while the weights are a horizontal segment in feature space. The horizontal chain and the notebook's seed three are both intentional choices from the course.

## `initial` (0:39–1:05)

It is easy to mix up node-v and M-zero-v. node-v stores the fixed map coordinates and never changes. M-zero-v stores the initial prototypes in feature space. The training function updates a copy of M, so the original array stays available for comparison. In the feature-space plot, the green dots are the data and the orange points are the horizontal initial chain.

## `function` (1:05–1:33)

The function accepts X, M, epochs, R-zero, seed, node, and an optional snapshots dictionary. It computes total as epochs times the number of observations, which here is forty times one hundred fifty, or six thousand updates. Two nested loops walk through the epochs and through the samples in each epoch.

## `bmu` (1:33–1:59)

Inside the loop, one random observation is drawn. Then NumPy subtracts x from every row of M, squares it, sums across the two features, and picks the smallest value with argmin. That single line is exactly j-star equals arg-min of the squared Euclidean distance. The winner index j is the row of the closest prototype.

## `schedules_mask` (1:59–2:33)

Next come the schedules. Epsilon is one minus t over total. The radius is R-zero times one minus t over total minus one. The denominator total minus one makes the radius reach zero exactly on the last update. The mask compares squared map distances to the BMU with r squared, so every node within map distance r is True. On a chain, that is the interval of nodes around the winner.

## `update` (2:33–3:01)

Only the True rows are changed. The indexed line adds epsilon times x minus the old weight to each selected row, which is exactly the hard-radius update equation. Nodes outside the mask keep their weights. Then t increases by one and the next random sample follows. Because radius and learning rate both fall, early updates move many nodes while late updates refine small local groups.

## `train_result` (3:01–3:25)

After every epoch, the code can store a copy of the weights in the snapshots dictionary. The three panels show the initial chain, the state after epoch twenty, and the final chain, all from the verified run. The chain has bent into the V while keeping its node order, and the raw result still contains a short folded segment.

## `wrap` (3:25–3:35)

So the mapping is simple. The BMU is argmin over squared distances, the neighbourhood is a mask on node distances, and the update is one indexed NumPy operation. Every mathematical symbol in the previous video appears in one executable line.

