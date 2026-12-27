# Spectral Clustering: From Graphs to Eigenvectors (01-spectral-clustering-fa)

## Scene `title` (0.0–24.26 s)

**English slide text**

- Spectral Clustering: From Graphs to Eigenvectors
- خوشه‌بندی طیفی: از گراف تا بردارهای ویژه

**Persian subtitles**

- `001.2–010.9` خوشه‌بندی طیفی روابط محلی را به گراف وزن‌دار تبدیل می‌کند.
- `011.5–021.8` ایده را از ابتدا می‌سازیم.

## Scene `motivation` (24.26–53.16 s)

**English slide text**

- Motivation: K-means fails on rings
- انگیزه: شکست K-means روی حلقه‌ها

**Persian subtitles**

- `025.0–035.8` K-means سلول‌های محدب می‌سازد و حلقه را نمی‌یابد.
- `036.5–050.3` نمایش را پیش از خوشه‌بندی تغییر می‌دهیم.

## Scene `graph` (53.16–82.22 s)

**English slide text**

- Similarity graph construction
- ساخت گراف شباهت

**Persian subtitles**

- `053.9–066.2` هر مشاهده یک رأس است و یال‌ها شباهت را نشان می‌دهند.
- `067.0–079.3` گراف kNN متقارن با قاعدهٔ اجتماع.

## Scene `laplacian` (82.22–112.32 s)

**English slide text**

- Adjacency, degree, Laplacian
- ماتریس‌های مجاورت، درجه، لاپلاسین

**Persian subtitles**

- `083.0–095.8` L = G - W و هویت فرم درجه‌دوم.
- `096.5–109.3` رأس‌های متصل باید مقادیر نزدیک بگیرند.

## Scene `eigenvectors` (112.32–140.62 s)

**English slide text**

- Eigenvectors and components
- بردارهای ویژه و مؤلفه‌ها

**Persian subtitles**

- `113.0–125.0` تعداد مقدارهای ویژهٔ صفر برابر مؤلفه‌هاست.
- `125.8–137.8` بردار ویژهٔ دوم کم‌نوسان‌ترین جهت است.

## Scene `cuts` (140.62–167.8 s)

**English slide text**

- Graph cuts and normalization
- برش گراف و نرمال‌سازی

**Persian subtitles**

- `141.3–152.8` mincut حالت تهی دارد و یک outlier را جدا می‌کند.
- `153.5–165.1` Ncut با حجم نرمال می‌کند.

## Scene `relaxation` (167.8–209.3 s)

**English slide text**

- From cuts to eigenproblem
- از برش به مسئلهٔ ویژه

**Persian subtitles**

- `168.8–186.5` کدگذاری افراز و آرام‌سازی به مسئلهٔ ویژه.
- `187.5–205.2` L f = λ G f و لاپلاسین متقارن نرمال‌شده.

## Scene `algorithm` (209.3–240.8 s)

**English slide text**

- The NJW algorithm
- الگوریتم Ng–Jordan–Weiss

**Persian subtitles**

- `210.1–223.5` گراف، درجه، لاپلاسین، بردارهای ویژه، Y.
- `224.3–237.7` نرمال‌سازی سطرها و K-means روی تعبیه.

## Scene `rings` (240.8–271.38 s)

**English slide text**

- Three concentric rings experiment
- آزمایش سه حلقهٔ هم‌مرکز

**Persian subtitles**

- `241.6–254.6` ۴۵۰ نقطه، سه حلقه، k=10.
- `255.3–268.3` با سه مختصات ARI برابر ۱٫۰۰ می‌شود.

## Scene `sensitivity` (271.38–299.04 s)

**English slide text**

- Sensitivity to graph construction
- حساسیت به ساخت گراف

**Persian subtitles**

- `272.1–283.8` k کوچک جزایر می‌سازد؛ k بزرگ محلی‌بودن را می‌کشد.
- `284.5–296.3` بازهٔ مفید k به c بستگی دارد.

## Scene `image` (299.04–333.51 s)

**English slide text**

- Application: image segmentation
- کاربرد: قطعه‌بندی تصویر

**Persian subtitles**

- `299.9–314.6` هر پیکسل یک رأس؛ ویژگی مکان و رنگ.
- `315.4–330.1` خوشه‌بندی طیفی بافت را از استروما جدا می‌کند.

## Scene `summary` (333.51–362.09 s)

**English slide text**

- Summary
- خلاصه

**Persian subtitles**

- `334.2–346.4` خط لوله: داده به گراف به لاپلاسین به بردارهای ویژه به تعبیه به K-means.
- `347.1–359.2` سه درس کلیدی.

