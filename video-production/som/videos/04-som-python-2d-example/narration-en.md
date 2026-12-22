# English narration script — Python Implementation of the Two-Dimensional SOM

Independent script for future voice-over recording. Not a transcription of the on-screen text or the subtitles. Organized by scene id; times match the silent video.

## `title` (0:00–0:07)

Now we read the Python code for the Gaussian mesh. The structure is close to the hard-radius function, but the neighbourhood part is different, so we will look carefully at every line that changes.

## `setup` (0:07–0:37)

The data line creates two hundred twenty uniform points in the unit square with seed seven. The map is built by a list comprehension over row index i and column index j, giving twenty-five fixed grid coordinates. The initial weights use five evenly spaced values from zero point two to zero point eight, repeated over the grid. The mesh has no knowledge of the data at this point.

## `gaussian_func` (0:37–1:07)

The function accepts X, M, node, the number of epochs, alpha-zero and alpha-one, sigma-zero and sigma-one, a seed, and snapshots. It copies M and computes total equals epochs times the number of observations, here thirty-five times two hundred twenty, which is seven thousand seven hundred. The defaults are the values used in the notebook.

## `bmu_sched` (1:07–1:37)

Inside the loops, a random sample is drawn and the BMU is found with the same squared-distance argmin as before. Then progress is t divided by max of total minus one and one. Alpha and sigma both interpolate linearly from their start to their end values using progress. At the last update, progress is one, so alpha equals alpha-one and sigma equals sigma-one.

## `gauss_h` (1:37–2:09)

Now the map part. The code subtracts the winner's map coordinate from every row of node, squares it, and sums across the two map coordinates. That is the squared map distance to the BMU. The line h equals exp of minus map-distance-squared over two sigma squared evaluates the Gaussian neighbourhood for every cell at once. The winner gets h equals one, and distant cells get progressively smaller positive weights.

## `update` (2:09–2:35)

The update line uses broadcasting. Alpha times h is a column vector with one value per prototype. It multiplies the difference x minus M for each row and adds the result to M. Unlike the hard-radius function, there is no Boolean mask: every prototype moves, but each one moves in proportion to its Gaussian weight. The learning rate alpha controls the overall step size, and sigma controls how wide the neighbourhood is.

## `loop_snapshots` (2:35–2:59)

The update counter increments after each observation, and at the end of each epoch the code saves a copy of M when snapshots are requested. The plot uses the mesh edges between row and column neighbours, not diagonal connections. The three panels show the initial mesh, the state after epoch eighteen, and the final trained mesh from the verified run.

## `wrap` (2:59–3:11)

So the Gaussian version differs from the hard-radius version in exactly one block: map distances become smooth exponential weights. The BMU, the loop structure, the schedules, and the snapshot mechanism follow the same pattern.

