# DBSCAN: Density-Based Clustering with Noise Detection (01-dbscan-density-based-clustering-fa)

## Scene `title` (0.0–16.58 s)

**English slide text**

- DBSCAN: Density-Based Clustering with Noise Detection
- Density-based clustering with noise detection

**Persian subtitles**

- `000.8–007.5` DBSCAN خوشه‌بندی چگالی‌مبنا با تشخیص نویز را معرفی می‌کند.
- `007.9–015.8` تعاریف، الگوریتم، پارامترها و محدودیت‌ها را می‌آموزیم.

## Scene `motivation` (16.58–35.48 s)

**English slide text**

- Motivation: non-convex clusters
- Why K-means fails and DBSCAN succeeds

**Persian subtitles**

- `017.0–021.1` K-means با مراکز کار می‌کند و نمی‌تواند هلال را دنبال کند.
- `021.3–026.4` DBSCAN فقط همسایگی کافی را بررسی می‌کند.
- `026.6–034.7` روی دو هلال، هر دو خوشه بازیابی می‌شوند.

## Scene `neighborhood` (35.48–61.22 s)

**English slide text**

- Density and point types
- eps, min_samples, core / border / noise

**Persian subtitles**

- `035.9–043.2` eps شعاع همسایگی و min_samples حداقل تعداد نقاط است.
- `043.4–051.8` نقطهٔ هسته‌ای حداقل min_samples همسایه در گوی eps دارد.
- `052.0–060.4` نقطهٔ مرزی به خوشه می‌پیوندد ولی گسترش نمی‌دهد.

## Scene `reachability` (61.22–99.29 s)

**English slide text**

- Density-based definitions
- Directly, reachable, connected

**Persian subtitles**

- `061.9–073.9` دسترس‌پذیری مستقیم یک گام از نقطهٔ هسته‌ای است.
- `074.2–086.6` دسترس‌پذیری بستار تراگذری این گام‌هاست.
- `086.9–098.0` خوشه مجموعهٔ بیشینهٔ نقاط همبند است.

## Scene `algorithm` (99.29–136.04 s)

**English slide text**

- The DBSCAN algorithm
- A single sweep with BFS expansion

**Persian subtitles**

- `099.8–110.8` DBSCAN یک بار نقاط را جارو می‌کند.
- `111.1–124.5` نقطهٔ هسته‌ای خوشهٔ جدید و صف همسایه‌ها را آغاز می‌کند.
- `124.8–135.0` فقط نقاط هسته‌ای صف را گسترش می‌دهند.

## Scene `parameters` (136.04–167.3 s)

**English slide text**

- Parameter selection
- eps, min_samples, k-distance plot

**Persian subtitles**

- `136.5–145.9` eps کوچک تکه‌تکه می‌کند و eps بزرگ ادغام می‌کند.
- `146.1–156.1` min_samples بزرگ آستانهٔ چگالی را بالا می‌برد.
- `156.4–166.4` نمودار k-فاصله زانو را به‌عنوان اکتشافی نشان می‌دهد.

## Scene `variable_density` (167.3–196.48 s)

**English slide text**

- The different-density limitation
- One global threshold is not enough

**Persian subtitles**

- `167.8–178.0` یک eps سراسری خوشه‌های چگالی متفاوت را نمی‌برازد.
- `178.2–187.7` eps کوچک ابر پراکنده را نویز می‌نامد.
- `188.0–195.5` eps بزرگ ساختارهای چگال را ادغام می‌کند.

## Scene `optics` (196.48–215.62 s)

**English slide text**

- OPTICS
- Ordering and reachability across densities

**Persian subtitles**

- `196.9–204.9` OPTICS به یک eps واحد متعهد نمی‌شود.
- `205.1–214.8` دره‌های نمودار دسترس‌پذیری خوشه‌ها را آشکار می‌کنند.

## Scene `hdbscan` (215.62–237.0 s)

**English slide text**

- HDBSCAN
- Hierarchical density and cluster stability

**Persian subtitles**

- `216.1–225.0` HDBSCAN سلسله‌مراتب چگالی را می‌سازد.
- `225.2–236.1` خوشه‌ها را بر اساس پایداری انتخاب می‌کند.

## Scene `summary` (237.0–263.1 s)

**English slide text**

- Summary
- DBSCAN, OPTICS, and HDBSCAN compared

**Persian subtitles**

- `237.7–251.3` DBSCAN با یک آستانهٔ سراسری خوشه‌ها را می‌یابد.
- `251.7–261.8` OPTICS و HDBSCAN چگالی متغیر را بهتر بررسی می‌کنند.

