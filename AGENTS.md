# Repository Agent Instructions

## Jupyter Book Markdown and mathematical notation

These rules are mandatory whenever creating or editing Markdown cells in Jupyter notebooks or Markdown pages in this repository.

### Math delimiters

- Use `$...$` for inline mathematics.
- Use `$$...$$` for display mathematics.
- Do not use the LaTeX-style Markdown delimiters `\\(...\\)` or `\\[...\\]`.

### Exact display-equation spacing

A display equation must have one blank line before the opening delimiter and one blank line after the closing delimiter. There must be **no blank line inside the display-math block**: the formula starts on the very next line after the opening `$$`, and the closing `$$` follows the final formula line immediately.

Required format:

```markdown
Explanatory text immediately before the equation.

$$
s(i)=\frac{1}{|G|-1}\sum_{j\in G,\,j\ne i}d(i,j)
-
\frac{1}{|H|}\sum_{j\in H}d(i,j)
$$

Explanatory text immediately after the equation.
```

Incorrect formats include:

- A blank line between the opening `$$` and the first formula line.
- A blank line between the last formula line and the closing `$$`.
- Missing blank lines separating the display-math block from surrounding prose.

### Editing and validation

- Apply these rules to **all affected language versions** of a lesson, not only the English notebook.
- When editing an `.ipynb` file, change Markdown cells only unless code changes are explicitly required. Do not alter code-cell contents while normalizing math formatting.
- Before committing, parse the notebook as JSON and scan every Markdown cell for:
  - unmatched display delimiters;
  - blank lines immediately inside a `$$` block;
  - missing blank lines immediately outside a display-math block;
  - forbidden `\\(...\\)` and `\\[...\\]` delimiters.
- Inspect the actual source representation of the Markdown cells; do not assume that visually rendered equations prove the source formatting is correct.
- Preserve the notebook's cell order, cell IDs, metadata, outputs, and execution counts unless the task explicitly requires changing them.
