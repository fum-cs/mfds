# Pedagogical Proposal: A New Self-Organizing Maps (SOM) Video Series

**Status:** Review-only planning document. No notebooks, source code, production files, videos, or generated assets were modified. No rendering was performed.

**Date:** 2026-12-22

**Primary sources:**

- English notebook: `notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb`
- Persian notebook: `fa/high-dimensional-spaces/Self-Organizing-Maps.ipynb`
- Production audit: `video-production/audit/SOM_V2_SOURCE_AUDIT.md`
- Live production workspace: `/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/som-videos/som-v2`

**Audience:** MFDS students at Ferdowsi University of Mashhad. Videos are silent, with English on-screen content and explanatory Persian subtitles.

---

## 1. Recommended series structure

**Recommended number of videos: 5.**

The five videos replace all four existing clips. Each video is independently understandable. A short recap of the SOM model is included at the start of videos 2–5, so no video depends on another.

| # | Proposed title | Est. duration | Core example | Neighbourhood variant |
|---|----------------|---------------|--------------|-----------------------|
| 1 | Self-Organizing Maps: Model, BMU, and Online Update | 210 s (3.5 min) | None (schematic 4×4 lattice) | Hard-radius and Gaussian (definitions) |
| 2 | SOM on V-Shaped Data: A One-Dimensional Chain | 165 s (2.75 min) | 150 points, 20-node chain | Hard-radius |
| 3 | A Two-Dimensional SOM Mesh on a Square Cloud | 180 s (3.0 min) | 220 points, 5×5 grid | Gaussian |
| 4 | Organizing Colours with a Two-Dimensional SOM | 170 s (2.83 min) | 500 RGB samples, 12×12 map | Hard-radius |
| 5 | From SOM Equations to Python Code | 200 s (3.33 min) | Code walkthrough of examples 2 and 4 | Both, as implemented |

**Total estimated duration:** 925 s (about 15.4 minutes).

Colour organization and the Python implementation are retained because each serves a distinct educational objective: colour shows a higher-dimensional feature space and its compression onto a 2-D map; the code video connects every mathematical term to an executable line. If scope must be reduced to four videos, merge Video 4 into Video 3 and keep the code walkthrough separate; do not drop the mesh example.

---

## 2. Video specifications

### Video 1 — Self-Organizing Maps: Model, BMU, and Online Update

**Composition key (suggested):** `SomModel`

**Estimated duration:** 210 s

**Learning objectives**

1. Explain why a SOM places prototypes on a fixed low-dimensional grid.
2. Distinguish feature space from map space.
3. Define prototype, best-matching unit (BMU), and map neighbourhood.
4. Write the hard-radius and Gaussian update rules.
5. Explain why the learning rate and neighbourhood width decrease during training.
6. Contrast SOM with K-means, especially neighbourhood cooperation and topology.
7. State the main limitation: a low-dimensional map may stretch, compress, or fold.

**Required prior knowledge**

- Vectors in \(\mathbb{R}^p\), Euclidean distance, and basic iterative optimization.
- No prior knowledge of SOM, clustering beyond K-means, or neural networks is assumed.

**Exact concepts and mathematical formulations**

- Fixed grid with \(q_1 \times q_2\) cells. One prototype \(m_j \in \mathbb{R}^p\) per cell.
- Map coordinate \(j=(r,c)\) is fixed. Prototype vector \(m_j\) changes during training.
- BMU: \(j^* = \arg\min_j \lVert x_i - m_j \rVert\).
- Hard-radius update: \(m_k \leftarrow m_k + \varepsilon(x_i - m_k)\), for all \(k\) with \(\lVert j^* - k \rVert_{\mathrm{map}} \le r\).
- General update: \(m_k \leftarrow m_k + h(\lVert j^* - k \rVert_{\mathrm{map}})(x_i - m_k)\).
- Gaussian neighbourhood: \(h_{cj}(t)=\exp\left(-\frac{\lVert r_j-r_c\rVert^2}{2\sigma(t)^2}\right)\).
- Schedules: \(\varepsilon(t)=1-\frac{t}{\text{total}}\), \(r(t)=R_0\left(1-\frac{t}{\text{total}-1}\right)\), with \(\text{total}=\text{epochs}\times \text{len}(X)\). Gaussian variant: \(\alpha(t)=\alpha_0+(\alpha_1-\alpha_0)\frac{t}{\text{total}-1}\), \(\sigma(t)=\sigma_0+(\sigma_1-\sigma_0)\frac{t}{\text{total}-1}\).
- K-means contrast: prototypes are not independent; grid adjacency is preserved.

**Examples and their role**

- No training dataset. A schematic \(4\times 4\) lattice with one input vector \(x\in\mathbb{R}^p\) illustrates the two spaces and the BMU.
- A small K-means illustration shows that permuting labels does not change the meaning of K-means centroids, whereas SOM adjacency does.

**Proposed visualizations and animations**

- Fixed lattice with white prototype circles; red BMU; dashed neighbourhood circle.
- Thin lines from every prototype to the input vector to show full connectivity.
- Update arrows from prototypes to \(x\), with arrow length proportional to \(h\).
- Progressive equation build-up using staged SVG variants.
- Schedule plots for \(\varepsilon\), \(r\), \(\alpha\), and \(\sigma\).

**English on-screen text and equations**

- Headings: "Two spaces", "Prototype and map coordinate", "Best-Matching Unit", "Neighbourhood update", "Schedules", "SOM vs K-means".
- Equations: BMU, hard-radius update, general update, Gaussian \(h\), schedules.

**Persian subtitle strategy and key explanations**

- Explain that map coordinates never move; only prototype vectors move.
- Explain "prototype" as a representative point in the original data space.
- Explain BMU as the closest prototype to the current observation.
- Explain that the neighbourhood is defined on the grid, not in the data space.
- Explain that broad cooperation comes first and local refinement comes later.
- Key terms to preserve: فضای ویژگی، فضای نقشه، پیش‌نمونه، واحد برنده (BMU)، همسایگی، نرخ یادگیری، شعاع همسایگی، گاوسی.

**Connections to other videos**

- Provides the notation and update rules used in videos 2–5. Later videos repeat the needed definitions locally, so this video is not a prerequisite in the dependency sense.

---

### Video 2 — SOM on V-Shaped Data: A One-Dimensional Chain

**Composition key (suggested):** `SomVChain`

**Estimated duration:** 165 s

**Learning objectives**

1. Interpret a 1-D chain of prototypes adapting to an upright V-shaped cloud.
2. Explain that the map coordinate order is preserved while feature-space positions change.
3. Apply the hard-radius online update to a concrete dataset.
4. Explain why the result may stretch or fold instead of forming a perfect copy of the data.

**Required prior knowledge**

- Video 1 concepts are helpful. The video opens with a 20-second recap of BMU, update, and schedules.

**Exact concepts and mathematical formulations**

- Data generation: \(u \sim \mathrm{Uniform}(0,1)\), \(\text{side}\in\{-1,+1\}\), \(X=(\text{side}\cdot u,\;u)+\mathcal{N}(0,0.06)\). The vertex is at the bottom; the arms open upward. The coordinate \(u\) is vertical along an arm; \(\text{side}\) selects the left or right arm.
- Map coordinates: \(\text{node}_v = (k,0)\) for \(k=0,\dots,19\).
- Initial prototypes: \(M_{0,v}=(k/19? \text{ linspace}(0,1,20),\;0)\), a horizontal chain in feature space.
- Training: hard-radius `som`, epochs = 40, \(R_0=2.0\), total = 6000 updates.
- Notebook-faithful run uses seed = 3. The existing production run used seed = 0; see Section 4.
- BMU and update as in Video 1.

**Examples and their role**

- The V-shaped cloud has no arm labels. The example shows that order emerges from neighbourhood cooperation, not from supplied labels.
- The final chain follows both arms but retains a short bridging segment. This is real algorithm output and illustrates folding.

**Proposed visualizations and animations**

- Data scatter with the upright V.
- Initial horizontal chain.
- One detailed online update: sample \(x\), red BMU, neighbourhood radius, update arrows, before/after positions.
- Training animation through early, middle, and final states.
- Final comparison panel: initial, middle, final.

**English on-screen text and equations**

- Headings: "The data", "Map space vs feature space", "One online update", "Training", "Result".
- Equations: BMU and hard-radius update for the V example.

**Persian subtitle strategy and key explanations**

- Explain that the algorithm does not know which arm a point belongs to.
- Explain the difference between the fixed 1-D map order and the changing 2-D feature-space positions.
- Explain that the bridging segment is not an error; SOM does not guarantee a distortion-free embedding.
- Key terms: ابر دادهٔ V‌شکل، زنجیرهٔ یک‌بعدی، حفظ ترتیب، کشیدگی، تاخوردگی.

**Connections to other videos**

- Applies the hard-radius variant from Video 1. Later videos use the same notation.

---

### Video 3 — A Two-Dimensional SOM Mesh on a Square Cloud

**Composition key (suggested):** `SomMesh`

**Estimated duration:** 180 s

**Learning objectives**

1. Explain how a 2-D grid of prototypes adapts to a 2-D cloud.
2. Distinguish the Gaussian neighbourhood from the hard-radius neighbourhood.
3. Explain the roles of \(\alpha(t)\) and \(\sigma(t)\).
4. Interpret mesh expansion from a central initial configuration.

**Required prior knowledge**

- Video 1 concepts are helpful. The video opens with a recap of BMU and the general update.

**Exact concepts and mathematical formulations**

- Data: \(X \sim \mathrm{Uniform}(0,1)^2\), 220 points.
- Map: \(5\times 5\) grid, \(\text{node}_{\mathrm{mesh}} = (i,j)\) for \(i,j=0,\dots,4\).
- Initial prototypes: \(M_{0,\mathrm{mesh}}\) on a \(0.2\) to \(0.8\) grid in feature space.
- Gaussian update: \(\alpha = \alpha_0+(\alpha_1-\alpha_0)\,\text{progress}\), \(\sigma = \sigma_0+(\sigma_1-\sigma_0)\,\text{progress}\), \(\text{progress}=t/(\text{total}-1)\).
- \(h=\exp(-\lVert r_j-r_c\rVert^2/(2\sigma^2))\), \(M \leftarrow M + (\alpha h)[:,\mathrm{None}](x-M)\).
- Parameters: epochs = 35, \(\alpha_0=0.35\), \(\alpha_1=0.04\), \(\sigma_0=2.5\), \(\sigma_1=0.35\), seed = 0, total = 7700.

**Examples and their role**

- The square cloud has no structure or labels. The example shows that a regular mesh can expand and adapt while keeping its grid topology.

**Proposed visualizations and animations**

- Initial central mesh, intermediate mesh, final mesh.
- Gaussian weight heatmap around the BMU.
- Schedule plots for \(\alpha\) and \(\sigma\).
- Map-coordinate grid overlay to show that grid indices do not move.

**English on-screen text and equations**

- Headings: "Gaussian neighbourhood", "Mesh coordinates", "Training", "Result".
- Equations: Gaussian \(h\), \(\alpha(t)\), \(\sigma(t)\), update.

**Persian subtitle strategy and key explanations**

- Explain the difference between hard-radius (yes/no neighbours) and Gaussian (smooth weights).
- Explain that \(\sigma\) controls how far the cooperation reaches.
- Explain that the mesh starts in the centre and expands to cover the data.
- Key terms: همسایگی گاوسی، پهنای همسایگی، ضریب یادگیری، شبکهٔ ثابت، گسترش مش.

**Connections to other videos**

- Uses the general update from Video 1 with a specific neighbourhood function.

---

### Video 4 — Organizing Colours with a Two-Dimensional SOM

**Composition key (suggested):** `SomColourMap`

**Estimated duration:** 170 s

**Learning objectives**

1. Represent an RGB colour as a point in \([0,1]^3\).
2. Explain how a 2-D SOM organizes 3-D colour samples.
3. Explain that similar colours become neighbours without a prescribed order.
4. Explain that a 2-D map cannot preserve all distances of a 3-D cube.

**Required prior knowledge**

- Video 1 concepts are helpful. The video opens with a recap of BMU and update.

**Exact concepts and mathematical formulations**

- Data: 500 samples \(x=(R,G,B)\in[0,1]^3\), generated with `default_rng(4)`.
- Map: \(12\times 12\), 144 prototypes, each \(m_i\in[0,1]^3\).
- Training: hard-radius `som`, epochs = 30, \(R_0=6.0\), seed = 0, total = 15000.
- Display: `C.reshape(12,12,3)` with origin lower and nearest-neighbour cells.
- Cell colour equals the prototype RGB vector. Sample cell values come from `validation/color_sample_cells.json`.

**Examples and their role**

- The colour example shows SOM in a feature space with a different dimension than the map.
- The initial colour grid is random; the final grid is the actual algorithm output.

**Proposed visualizations and animations**

- Schematic RGB cube and a 2-D grid.
- Initial random colour grid.
- Training evolution snapshots.
- Final colour grid with sample cell RGB table.
- Optional comparison with K-means to show the value of adjacency.

**English on-screen text and equations**

- Headings: "RGB data", "Initial map", "Learning", "Final map".
- Equations: \(x=(R,G,B)\in[0,1]^3\), \(m_i\in[0,1]^3\), hard-radius update, reshape.

**Persian subtitle strategy and key explanations**

- Explain RGB as three numbers between 0 and 1.
- Explain that the map is a display; the feature space is 3-D.
- Explain that no colour names or target order are given to the algorithm.
- Explain that some similar colours remain close because the 2-D grid compresses the 3-D cube.
- Key terms: فضای RGB، مکعب رنگ، شبکهٔ دوبعدی، فشرده‌سازی، نظم یادگرفته‌شده.

**Connections to other videos**

- Applies the hard-radius variant to a 3-D feature space.

---

### Video 5 — From SOM Equations to Python Code

**Composition key (suggested):** `SomPython`

**Estimated duration:** 200 s

**Learning objectives**

1. Connect each SOM equation to the corresponding Python line.
2. Explain the roles of `X`, `node`, and `M`.
3. Explain how BMU selection, neighbourhood masking, and updates are implemented.
4. Explain how schedules are computed.
5. Explain validation of generated data with `np.allclose`.

**Required prior knowledge**

- Basic Python and NumPy. The video recaps the equations from Video 1.

**Exact concepts and mathematical formulations**

- `som(X, M, epochs, R0, seed, node, snapshots)`.
- `rng = np.random.default_rng(seed)`.
- `total = epochs * len(X)`.
- BMU: `j = np.argmin(((M - x) ** 2).sum(axis=1))`.
- Schedules: `eps = 1.0 - t / total`, `r = R0 * (1.0 - t / (total - 1))`.
- Neighbourhood mask: `((node - node[j]) ** 2).sum(axis=1) <= r ** 2`.
- Update: `M[neighbours] += eps * (x - M[neighbours])`.
- Gaussian variant: `som_gaussian` with `alpha`, `sigma`, and `h`.
- Colour display: `C.reshape(Q, Q, 3)`.

**Examples and their role**

- The V example shows the hard-radius implementation.
- The colour example shows the same function in 3-D feature space and the reshape operation.

**Proposed visualizations and animations**

- Code view with line highlighting.
- Equation panel beside the corresponding code line.
- Data-flow diagram: data generation -> training -> snapshots -> rendering.
- Validation check: course function vs instrumented function.

**English on-screen text and equations**

- Headings: "Setup", "Loops", "BMU", "Neighbourhood", "Update", "Validation".
- Equations: BMU, update, schedules, reshape.

**Persian subtitle strategy and key explanations**

- Explain that `node` stores fixed map coordinates and `M` stores prototypes.
- Explain that `M.copy()` protects the initial weights.
- Explain that `argmin` implements the BMU equation.
- Explain that the mask implements the neighbourhood condition.
- Key terms: پیاده‌سازی، تابع، حلقه، ماسک همسایگی، اعتبارسنجی.

**Connections to other videos**

- Connects videos 1–4 to executable code.

---

## 3. Overall conceptual progression and rationale

1. **Model and algorithm first.** Students need the two-space distinction and the update rule before they can interpret any animation.
2. **V-shaped data second.** A 1-D map in a 2-D feature space is the simplest case of topology preservation. It makes order preservation and folding visible.
3. **2-D mesh third.** The mesh example introduces the Gaussian neighbourhood and shows a different neighbourhood function explicitly. It follows the V example because the update rule is already known.
4. **Colour organization fourth.** The colour example changes the feature-space dimension, not the algorithm. It belongs after the 2-D mesh so that students can separate "neighbourhood function" from "feature-space dimension".
5. **Python implementation last.** Code is easier to follow after students have seen the mathematics and the visual results.

This order moves from definition to simple example, to a richer neighbourhood, to a higher-dimensional feature space, and finally to implementation. Each video repeats the definitions it needs, so no video is a prerequisite.

---

## 4. Inconsistencies, omissions, and unclear explanations in the notebooks

The following items should be resolved or explicitly documented before implementation. Cell references use the notebook cell IDs.

| # | Notebook | Cell ID | Issue | Suggested resolution |
|---|----------|---------|-------|----------------------|
| 1 | English | `af425260` | Says `side` selects the "upper or lower arm", but \(X=(\text{side}\cdot u,\;u)\) places side \(+1\) on the right and \(-1\) on the left. | Change to "left or right arm". The Persian cell `af425260` already uses left/right. |
| 2 | English | `f93d7256` | Code comment says "upper (+1) or lower (-1) arm". | Change comment to "right (+1) or left (-1) arm". |
| 3 | English | `som-v-run-code` (cell 11) | Trains the V example with `seed=3`. Production used `seed=0` and its README incorrectly states that the notebook has no explicit V training call. | Use `seed=3` for a notebook-faithful video, or document the deviation. |
| 4 | Production source | `prepare_data.py` (`M0_v`) | Initial V chain is vertical: `np.c_[np.full(n_nodes, 0.55), np.linspace(-0.6, 0.6, n_nodes)]`. The English notebook cell `f93d7256` uses a horizontal chain: `np.c_[np.linspace(0.0, 1.0, n_nodes), np.zeros(n_nodes)]`. | Use the notebook's horizontal chain. Keep `node_v` as the fixed 1-D map coordinates. |
| 5 | English | `som-mesh-intro`, `som-mesh-code` | The mesh example uses a Gaussian neighbourhood. The existing production intro visualization uses a hard-radius neighbourhood. | Implement Gaussian for the mesh video. Keep hard-radius only for the V and colour examples. State the variant explicitly. |
| 6 | English | `som-examp-01`, `2d3592ff`, `som-init-001`, `f180be08`, `444d8500`, `som-loop-001`, `4dee02b0` | The optional manifold example references `M` in cells `444d8500` and `4dee02b0` without defining a training call. The example cannot run as written. | Add an explicit training cell with a stated variant, or mark the example as illustrative only. Do not use it in videos until fixed. |
| 7 | English | `som-tail-001` | The batch variant formula uses \(w_{ij}\) but does not define it precisely. | Define \(w_{ij}=h(\lVert r_j-r_{c_i}\rVert)\), where \(c_i\) is the BMU of \(x_i\). State that this is a separate variant not used in the three main examples. |
| 8 | English | `f93d7256` | Map coordinates (`node_v`) use integer indices, while prototypes use feature-space units. The scale difference is not stated. | Add a sentence: map coordinates are fixed grid indices and are independent of feature-space units. |
| 9 | English | `som-mesh-code` | Same scale issue as above for `node_mesh` and `M0_mesh`. | Add the same clarifying sentence. |
| 10 | English | `som-algo-001` | Prose gives \(\varepsilon\) and \(r\) qualitatively but not their explicit schedules, although the code defines them. | Add \(\varepsilon(t)=1-t/\text{total}\) and \(r(t)=R_0(1-t/(\text{total}-1))\) to the text. |
| 11 | English | `som-colcode-1` | `default_rng(4)` is consumed first for `colours` and then for `C0`. The order is implicit. | Document the RNG consumption order so regeneration stays reproducible. |
| 12 | Persian | `af425260` | Uses left/right arm wording, while the English cell uses upper/lower. The two language versions disagree. | Align the English wording to the Persian wording, because the geometry supports left/right. |
| 13 | English | `som-sits-01` | Learning objectives are notebook-focused and include phrases that assume course context. | For video scripts, remove "as we saw" phrasing and state prerequisites explicitly. |

---

## 5. Technical risks in the existing production pipeline

1. **Neighbourhood variant mismatch.** The intro mesh uses a hard-radius neighbourhood, while the course mesh example uses Gaussian. A new mesh video must implement Gaussian faithfully.
2. **V example mismatches.** The production initial chain is vertical and training uses `seed=0`; the notebook uses a horizontal chain and `seed=3`. These differences affect every frame of Video 2.
3. **Generated data dependency.** `intro.json`, `vdata.json`, and `color.json` are large generated files and are not in the MFDS snapshot. They must be regenerated before rendering. Stale data would invalidate the videos.
4. **No assertion for the intro run.** `prepare_data.py` asserts equality for V and colour runs, but not for the intro run. Add an assertion for the intro run as well.
5. **Subtitle geometry.** The current 196 px strip and 290 px tray are larger than necessary. `build_subs.py` rebalances cues with more than two lines, but long cues can still clip. Redesign the geometry and validate every cue for wrapping and clipping. Keep Yas at 44 px.
6. **Small English text and equations.** Current sizes (title 38 px, subtitle 21 px, equation heights 42–94 px, code 23 px) are too small for phones. Increase them and check layout.
7. **Branding and slide numbers.** The branding block needs a small downward move. Slide numbering does not exist yet and must be added in the lower-left area.
8. **Colour encoding shift.** H.264 `yuv420p` can shift saturated RGB cell colours slightly. Prototype colours fed to the renderer are exact, but rendered frames may differ by a few code values.
9. **Optional example unusable.** The manifold example cannot run as written. Do not include it unless the notebook is fixed.
10. **Environment coupling.** `render.sh` depends on the OpenMontage `remotion-composer` installation, a fixed Python virtual environment, fixed FFmpeg and LaTeX paths, and the `remotion/node_modules` symlink. Path or version changes can break rendering.
11. **Manual validation burden.** There are no automated visual tests. Every cue, equation, and scene must be checked manually, including full-clip inspection for blank frames and overlaps.
12. **Audit snapshot is immutable.** Do not edit files under `video-production/audit/som-v2-source/`.

---

## 6. Open decisions for the instructor

1. Should the V example use `seed=3` (notebook) or `seed=0` (existing production)?
2. Should colour organization and the Python walkthrough remain separate videos, or be merged to keep four videos?
3. Should the optional manifold example be repaired and included as a sixth video, or omitted?
4. What exact subtitle strip height and branding offset should be used in the redesigned layout?

---

## 7. Implementation note

This document is planning only. Implementation should follow the source-of-truth discipline in `video-production/prompts/SOM_VIDEO_AGENT_SYSTEM_PROMPT.md`: edit authoritative source files, regenerate outputs, verify with `np.allclose`, and validate renders before replacing any existing export.