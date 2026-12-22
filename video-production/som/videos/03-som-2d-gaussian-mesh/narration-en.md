# English narration script — Two-Dimensional SOM and the Gaussian Neighbourhood

Independent script for future voice-over recording. Not a transcription of the on-screen text or the subtitles. Organized by scene id; times match the silent video.

## `title` (0:00–0:07)

In the second example, the map itself is two-dimensional: a five by five grid of twenty-five prototypes. The data are two hundred twenty points spread across a square. The key new idea is the neighbourhood function.

## `model2d` (0:07–0:33)

Map space is now a five by five grid with fixed integer coordinates from zero to four in each direction. Every grid cell owns a prototype in the two-dimensional feature space. Initially the twenty-five prototypes form a regular mesh covering only the central square from zero point two to zero point eight. Map neighbours are cells one grid step apart; they stay neighbours forever.

## `gaussian` (0:33–1:07)

The course uses a Gaussian neighbourhood. For a winner at map coordinate r-c and another cell at r-j, the weight is exp of minus the squared map distance divided by two sigma squared. At the winner the weight is one, and it decays smoothly with grid distance. There is no hard cutoff. Compare this with the hard-radius rule: there every cell inside the radius gets the same weight one, and cells outside get zero. The Gaussian update multiplies the learning rate alpha and the weight h, so distant cells move a little rather than all or nothing.

## `gauss_sched` (1:07–1:29)

Two schedules control the process. Alpha starts at zero point thirty-five and ends at zero point zero four. Sigma starts at two point five cells and ends at zero point thirty-five. Both interpolate linearly with progress, which is t divided by total minus one. Early on, sigma is broad enough to coordinate distant grid cells; late in training, sigma is below one cell, so each observation mainly refines its local neighbourhood.

## `mesh_data` (1:29–1:55)

Here is the actual dataset from the notebook: two hundred twenty uniform points in the unit square, generated with random seed seven. The map coordinates are a five by five row-major grid, twenty-five rows. The initial prototypes are built from a linspace of five values between zero point two and zero point eight, repeated for the two coordinates. Training uses seed zero, thirty-five epochs, and seven thousand seven hundred online updates.

## `mesh_step` (1:55–2:29)

Watch one real update. A point x is sampled. The BMU is the prototype closest to x in feature space. The right panel shows the Gaussian weights over the five by five grid for the current sigma: brightest at the winner, fading smoothly outward. Every cell moves toward x, scaled by alpha times its own weight. Unlike the hard-radius case, the whole grid receives a small update.

## `mesh_training` (2:29–3:13)

During training, the mesh expands from the centre toward the edges of the square and bends to follow the cloud. The grid lines remain connected in the same order, but their lengths and angles change. The schedules shrink the plasticity: broad movements happen first, and later steps make smaller local corrections.

## `mesh_result` (3:13–3:37)

The three panels show the initial mesh, the state after epoch eighteen, and the final mesh. The result covers the square without separating it into unrelated clusters. This is neighbourhood cooperation at work, not a guarantee of a distortion-free map: the mesh can still stretch and shear where the data pull it.

