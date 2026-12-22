# English narration script — Video 4: Python Implementation of the Two-Dimensional SOM

- **Video:** 4
- **Title:** Python Implementation of the Two-Dimensional SOM
- **Language:** English
- **Total duration:** 3:11 (191 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — Python Implementation of the Two-Dimensional SOM

**Approx. time:** 0:00–0:07 (0–7 s, 7 s)

Now we read the Python code for the Gaussian mesh. The structure is close to the hard-radius function, but the neighbourhood part is different, so we will look carefully at every line that changes.

## Scene 2 — `setup` — Data and initial mesh

**Approx. time:** 0:07–0:37 (7–37 s, 30 s)

The data line creates two hundred twenty uniform points in the unit square. The map is built by a list comprehension over row index i and column index j, giving twenty-five fixed grid coordinates. The initial weights use five evenly spaced values from zero point four to zero point six, repeated over the grid. The mesh has no knowledge of the data at this point.

## Scene 3 — `gaussian_func` — The som_gaussian function

**Approx. time:** 0:37–1:07 (37–67 s, 30 s)

The function accepts X, M, node, the number of epochs, alpha-zero and alpha-one, sigma-zero and sigma-one, and snapshots. It copies M and computes total equals epochs times the number of observations, here thirty-five times two hundred twenty, which is seven thousand seven hundred. The defaults are the values used in the Gaussian mesh example.

## Scene 4 — `bmu_sched` — BMU and the α, σ schedules

**Approx. time:** 1:07–1:37 (67–97 s, 30 s)

Inside the loops, a random sample is drawn and the BMU is found with the same squared-distance argmin as before. Then progress is t divided by the maximum of total minus one and one. Alpha and sigma both interpolate linearly from their start to their end values using progress. At the last update, progress is one, so alpha equals alpha-one and sigma equals sigma-one.

## Scene 5 — `gauss_h` — Map distances and Gaussian weights

**Approx. time:** 1:37–2:09 (97–129 s, 32 s)

Now the map part. The code subtracts the winner's map coordinate from every row of node, squares it, and sums across the two map coordinates. That is the squared map distance to the BMU. The line h equals exp of minus map-distance-squared over two sigma squared evaluates the Gaussian neighbourhood for every cell at once. The winner gets h equals one, and distant cells get progressively smaller positive weights.

## Scene 6 — `update` — Vectorised update

**Approx. time:** 2:09–2:35 (129–155 s, 26 s)

The update line uses broadcasting. Alpha times h is a column vector with one value per prototype. It multiplies the difference x minus M for each row and adds the result to M. Unlike the hard-radius function, there is no Boolean mask: every prototype moves, but each one moves in proportion to its Gaussian weight. The learning rate alpha controls the overall step size, and sigma controls how wide the neighbourhood is.

## Scene 7 — `loop_snapshots` — Snapshots and mesh drawing

**Approx. time:** 2:35–2:59 (155–179 s, 24 s)

The update counter increments after each observation, and at the end of each epoch the code saves a copy of M when snapshots are requested. The plot uses the mesh edges between row and column neighbours, not diagonal connections. The three panels show the initial mesh, the state after epoch eighteen, and the final trained mesh from the verified run.

## Scene 8 — `wrap` — Gaussian ↔ hard radius

**Approx. time:** 2:59–3:11 (179–191 s, 12 s)

So the Gaussian version differs from the hard-radius version in exactly one block: map distances become smooth exponential weights. The BMU, the loop structure, the schedules, and the snapshot mechanism follow the same pattern.

