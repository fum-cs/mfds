# Practical 3: Image Segmentation, Regression, and a Neural Network

<div class="langswitch langswitch-ltr">
  <strong>English</strong> · <a href="#lang-fa">فارسی</a>
</div>

## What you build

One notebook that starts with **segmenting a photograph**, then tests **a linear model** on data from the same image, and finally compares **a small neural network** with the linear model. The link between the three parts: all three are prediction problems on pixel features.

### Related pages

* [Image segmentation with K-means](../high-dimensional-spaces/Image-Segmentation-K-Means.ipynb)
* [Linear regression](../learning/Linear-Regression.ipynb)
* [MLP and backpropagation](../learning/MLP-and-Backpropagation.ipynb)
* [Otsu thresholding exercise](otsu-thresholding-exercise.md)

---

## Part 1: Segmentation with K-means

1. Take a colour photograph and arrange it as `N × 3` (the colour channels).
2. Segment with `KMeans` for `K = 2, 3, 4, 6` and show the labels each time in the colour of their centres.
3. Choose `K` with the elbow method (WCSS against `K`) and with the silhouette score. Which `K` does each rule suggest?
4. For `K = 2`, compare the result with Otsu thresholding. Where do they agree and where not?
5. Add the pixel coordinates as two more features and change their weight `λ`. Show the effect of `λ` in one row of three images.
6. Run one SLIC (superpixel) segmentation and say what superpixels add.

**Question:** why does K-means on colour lose sharp edges?

---

## Part 2: Linear and polynomial regression

1. Make a simple function with noise (for example `y = sin(2πx) + ε`) with 100 points.
2. Fit polynomial models of degree 1 to 12. Report the training and test error for each degree.
3. Plot the training and test error against the degree. Where does overfitting start?
4. For degree 1 and 3, find the parameters once with the normal equations and once with gradient descent. How large is the difference, and why?
5. Change the learning rate of gradient descent (`0.001`, `0.01`, `0.1`) and report the number of steps to convergence. Which rate diverges?
6. Grow the training set from 10 to 100 points. Does the overfitting of degree 12 go down?

**Question:** why does the test error have a U shape? Explain it with your own numbers.

---

## Part 3: A small neural network

1. Solve the XOR problem with a network that has one hidden layer. Count its parameters.
2. Try the same problem with logistic regression (no hidden layer). Compare the accuracy.
3. Vary the hidden layer size from 1 to 16 and plot the accuracy. From which size does it stop changing?
4. Make a set of concentric circles and train the same network on it. Draw the decision boundary.
5. Cut the training set to 5%. Report the gap between training and test accuracy. Is this the same overfitting as in Part 2, or something else?
6. (Optional) Predict: if you reduce the input features to two with PCA, what happens to the accuracy? Test it and check your prediction.

**Question:** what does one hidden layer give the model that linear regression does not? Show it with the decision boundary.

---

## Report questions

1. In Part 1, did the two rules choose the same `K`? If not, which one did you take, and why?
2. In Part 2, what was the test error at degree 12? How many times the error at degree 3?
3. In Part 3, how many parameters does the XOR network have? Compare this with logistic regression.
4. Which part needed the finest tuning, and why? Name one parameter and its range.

## Marking

| Part | Weight | What is marked |
|---|---|---|
| Part 1 | 35% | Correct segmentation, `K` chosen by two rules, comparison with Otsu, the `λ` effect |
| Part 2 | 30% | Error curve, two fitting methods, learning-rate behaviour |
| Part 3 | 25% | XOR solved, parameter count, decision boundary, overfitting test |
| Report | 10% | Short numeric answers |

## Practical notes

* Before segmenting, convert the image to `float` and scale the intensities to 0 to 1, so that K-means treats the colours and the pixel coordinates on one scale.
* In Part 2, score every degree on the same train/test split so the comparison is fair.
* In PyTorch, set `torch.manual_seed(0)` and keep the initial weights fixed.
