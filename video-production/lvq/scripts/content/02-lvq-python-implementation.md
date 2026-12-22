# LVQ Python Implementation (02-lvq-python-implementation)

## Scene `title` (0–6 s)

**English slide text**

- LVQ Python Implementation
- Code walkthrough and visualization

**Persian subtitles**

- `000.5–003.0` در این ویدیو پیاده‌سازی پایتون LVQ1 را بررسی می‌کنیم.
- `003.2–005.8` هر مرحلهٔ ریاضی را به کد اجرایی وصل می‌کنیم.

## Scene `setup` (6–30 s)

**English slide text**

- Setup: data and standardization
- make_mixture, standardize

**Persian subtitles**

- `006.4–012.0` سه کلاس، دو ویژگی، صد نقطه به ازای هر کلاس.
- `012.2–018.0` ده مرکز خوشه به ازای هر کلاس با نویز گاوسی.
- `018.2–024.0` ویژگی‌ها فقط با آمار آموزش استاندارد می‌شوند.
- `024.2–029.4` seed ثابت تضمین تکرارپذیری را می‌دهد.

## Scene `ncm-code` (30–55 s)

**English slide text**

- NCM prototype computation
- One mean per class

**Persian subtitles**

- `030.4–036.0` NCM یک میانگین حسابی به ازای هر کلاس محاسبه می‌کند.
- `036.2–042.0` این ساده‌ترین پایه است.
- `042.2–048.0` سه پیش‌نمونه می‌دهد.
- `048.2–054.4` اما برای کلاس‌های چندوجهی بسیار ساده است.

## Scene `kmeans-code` (55–80 s)

**English slide text**

- K-means prototypes
- R centres per class

**Persian subtitles**

- `055.4–061.0` K-means به‌طور جداگانه در هر کلاس اجرا می‌شود.
- `061.2–067.0` R مرکز به ازای هر کلاس.
- `067.2–073.0` برچسب‌ها داده را تقسیم می‌کنند.
- `073.2–079.4` K-means خودش بدون نظارت است.

## Scene `lvq-code` (80–110 s)

**English slide text**

- LVQ1 update loop
- Online attract/repel

**Persian subtitles**

- `080.4–086.0` LVQ1 آنلاین است.
- `086.2–092.0` برای هر مشاهده نزدیک‌ترین پیش‌نمونه را پیدا می‌کند.
- `092.2–098.0` اگر برچسب‌ها یکسان باشند جذب، اگر متفاوت باشند دفع.
- `098.2–104.0` نرخ یادگیری به صورت اپسیلون‌صفر تقسیم بر یک به‌اضافهٔ دوره کاهش می‌یابد.
- `104.2–109.4` فقط برنده در LVQ1 به‌روز می‌شود.

## Scene `predict-code` (110–130 s)

**English slide text**

- Prediction function
- Nearest prototype

**Persian subtitles**

- `110.4–116.0` پیش‌بینی از فاصلهٔ اقلیدسی مربعی استفاده می‌کند.
- `116.2–122.0` تا همهٔ پیش‌نمونه‌ها.
- `122.2–129.4` برچسب کلاس argmin را برمی‌گرداند.

## Scene `training-run` (130–155 s)

**English slide text**

- Training run
- 150 epochs, eps0=0.1

**Persian subtitles**

- `130.4–136.0` با شروع از جایگاه‌های K-means.
- `136.2–142.0` LVQ پیش‌نمونه‌ها را در صد و پنجاه دوره به‌روز می‌کند.
- `142.2–148.0` پیش‌نمونه‌ها از مرزها دور می‌شوند.
- `148.2–154.4` میانهٔ فاصلهٔ هر پیش‌نمونه تا نزدیک‌ترین پیش‌نمونهٔ دشمن رشد می‌کند.

## Scene `results` (155–175 s)

**English slide text**

- Results and errors
- Training and test error

**Persian subtitles**

- `155.4–161.0` خطاهای آموزش و آزمون برای NCM، K-means و LVQ1.
- `161.2–167.0` مقایسه می‌شوند.
- `167.2–174.4` خطای آزمون معیار صادقانه است.

## Scene `summary` (175–180 s)

**English slide text**

- Summary
- Reproducible LVQ pipeline

**Persian subtitles**

- `175.4–179.4` خط لوله قابل تکرار است.

