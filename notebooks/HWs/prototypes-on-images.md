# Practical 1: Prototypes on One Image, from VQ to SOM and LVQ

<div class="langswitch langswitch-ltr">
  <strong>English</strong> · <a href="#lang-fa">فارسی</a>
</div>

## What you build

One notebook that uses the same photograph three times: once to **compress** it with vector quantization (VQ), once to **lay its colours on a map** with a self-organizing map (SOM), and once to **separate two regions** with learning vector quantization (LVQ). All three parts share one image and one preprocessing step, so you can compare the results directly.

### Related pages

* [Vector quantization and image compression](../high-dimensional-spaces/Vector-Quantization.ipynb)
* [Self-organizing maps](../high-dimensional-spaces/Self-Organizing-Maps.ipynb)
* [Learning vector quantization](../high-dimensional-spaces/Learning-Vector-Quantization.ipynb)
* [Images as high-dimensional data](../high-dimensional-spaces/Images-as-High-Dimensional-Data.ipynb)
* [Clustering images](../high-dimensional-spaces/Image-Clustering.ipynb)

## Data

Take one grayscale or colour photograph (a portrait, a landscape, or your own picture). If it is colour, convert it to 8-bit grayscale in Part 1 and use the colour version in Parts 2 and 3. Choose a size that keeps the run under a few minutes; for 2×2 blocks, use dimensions that are a multiple of 2.

---

## Part 1: Vector quantization and the rate/distortion curve

1. Cut the image into `bs × bs` blocks and treat each block as one vector.
2. Build a codebook with `KMeans` and rebuild the image. Write a function that returns the rate (bits per pixel), MSE and PSNR.
3. For `bs = 2` and `K = 4, 16, 64, 256`, make the rate/distortion table and plot the curve on log axes.
4. Repeat with `bs = 4` and a fixed `K = 16`. Which knob is cheaper?
5. Build a random codebook (sample a few blocks) and compare its distortion with the K-means codebook at the same rate.
6. Compute the storage cost of the codebook: `K × bs²` values of 8 bits. For `K = 256` and `bs = 2`, what percentage of the image size is that?

**Question:** at the same rate, how do you explain the visual difference between the two rebuilt images?

---

## Part 2: A SOM on the pixel colours

1. Put the colour pixels in an `N × 3` array (one row per pixel).
2. Write a SOM with a `10 × 10` grid and the neighbourhood update (or reuse section 5 of the SOM page). Decrease the learning rate and the neighbourhood radius over time.
3. Draw the map with each cell in the colour of its prototype. You get a 10×10 colour map.
4. Take 5000 random pixels, find the winning cell, and plot them on the map. Which parts of the image fall on which part of the map?
5. Build the same number of prototypes with `KMeans`. Report the reconstruction MSE of both methods.
6. Shuffle the initial prototypes and learn the map again. How much does the map change?

**Question:** what does the SOM have that K-means does not, and what does it cost?

---

## Part 3: LVQ with labels you make yourself

1. Build a foreground mask with Otsu's method (or a manual threshold). This mask is the class label of every pixel: 0 background, 1 foreground.
2. Split the pixels into a training and a test part (for example 20% training).
3. Baseline: take one mean per class and classify by the nearest mean. Report the test accuracy.
4. Run LVQ1 with `R = 1, 3, 5` prototypes per class and a decreasing learning rate. Report the test accuracy for each `R`.
5. Show the accuracy on the image as a colour mask: correct and wrong pixels in two colours.
6. Plot accuracy against `R`. From which `R` does the gain stop?

**Question:** why is LVQ better than the mean classifier here, or why not? Answer with numbers.

---

## Report questions

1. In Part 1, compare rate and distortion for the two block sizes at an equal bit budget. Which visual artefact appears?
2. In Part 2, is the order of colours on the map meaningful or random? Give one example.
3. In Part 3, if you take the labels from another threshold (for example Otsu on the green channel), how much does the LVQ accuracy change?
4. Which part took the longest? Give a number from `time` or `%timeit`.

## Marking

| Part | Weight | What is marked |
|---|---|---|
| Part 1 | 30% | Correct table and curve, codebook cost, random-codebook comparison |
| Part 2 | 35% | Correct update, readable colour map, quantitative comparison with K-means |
| Part 3 | 25% | Test accuracy for the `R` values, error mask |
| Report | 10% | Short numeric answers to the questions |

## Practical notes

* Before any computation, run `print(img.dtype, img.min(), img.max())`. If the values are in 0 to 1, multiply by 255 and convert to `uint8`.
* Set `random_state` everywhere so the results repeat.
* If the run is slow, halve the image size; the results stay qualitative.
