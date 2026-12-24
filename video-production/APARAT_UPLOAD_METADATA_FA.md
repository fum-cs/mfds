# Aparat Upload Metadata — Silent Educational Videos (SOM & LVQ)

این فایل شامل تمام اطلاعات لازم برای بارگذاری دستی هفت ویدیوی آموزشی بی‌صدا (پنج ویدیوی Self-Organizing Map و دو ویدیوی Learning Vector Quantization) در آپارات است. ویدیوها دارای صدا نیستند؛ متن روی تصویر انگلیسی و زیرنویس فارسی است.

## Playlist names

1. `Self-Organizing Maps (SOM) | نقشه‌های خودسازمان‌ده`
2. `Learning Vector Quantization (LVQ) | یادگیری کوانتیزه‌سازی برداری`

## Files in this repo (and what is not)

- **In repo:** `video-production/som/videos/<slug>/subtitles.fa.srt`, `video-production/lvq/videos/<slug>/subtitles.fa.srt` (Persian SRT, UTF-8) and `video-production/{som,lvq}/videos/<slug>/metadata.md`.
- **Not in repo:** the MP4 video files. They are to be uploaded to Aparat manually; do not commit them (keeps the repo light).
- **This report:** `video-production/APARAT_UPLOAD_METADATA_FA.md`.

## Summary table

| # | Video file | Title (Persian) | Playlist |
|---|------------|-----------------|----------|
| 1 | `01-som-fundamentals-v-example.mp4` | مبانی نقشهٔ خودسازمانده (SOM) و مثال دادهٔ V‌شکل | SOM |
| 2 | `02-som-python-v-example.mp4` | پیاده‌سازی پایتون SOM برای دادهٔ V‌شکل | SOM |
| 3 | `03-som-2d-gaussian-mesh.mp4` | SOM دوبعدی و همسایگی گاوسی | SOM |
| 4 | `04-som-python-2d-example.mp4` | پیاده‌سازی پایتون SOM دوبعدی | SOM |
| 5 | `05-som-colour-organization.mp4` | سازمان‌دهی رنگ‌ها با SOM دوبعدی | SOM |
| 6 | `01-lvq-fundamentals.mp4` | مبانی LVQ: طبقه‌بندی مبتنی بر پیش‌نمونه | LVQ |
| 7 | `02-lvq-python-implementation.mp4` | پیاده‌سازی پایتون LVQ | LVQ |

---

## 1. SOM Fundamentals and the V-Shaped Example

**Video file (not stored in repo; upload to Aparat):** `01-som-fundamentals-v-example.mp4`
**Duration:** 4:49 (289 s) · 1920×1080 · 30 fps · H.264 · بدون صدا

### Title

مبانی نقشهٔ خودسازمانده (SOM) و مثال دادهٔ V‌شکل

### Description

ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که نقشهٔ خودسازمانده (SOM) را به‌عنوان یک روش یادگیری بدون‌نظارت، معرفی‌شده توسط تیوو کوهونن در اوایل دههٔ ۱۹۸۰، معرفی می‌کند: شبکهٔ ثابت نقشه، پیش‌نمونه‌ها در فضای ویژگی، واحد برنده (BMU)، قاعدهٔ به‌روزرسانی همسایگی و برنامهٔ کاهش نرخ یادگیری و شعاع. سپس روش روی دادهٔ V‌شکل با زنجیرهٔ یک‌بعدی یازده‌گرهی اجرا می‌شود که به‌صورت پاره‌خط افقی در ارتفاع 0.5 مقداردهی اولیه شده است. یک اجرای اختیاری دیگر با ترتیب تصادفی متفاوت نشان می‌دهد که زنجیره می‌تواند نزدیک رأس پیچ بخورد.

صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html
مخزن درس: https://github.com/fum-cs/mfds
منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد (CC0 طبق اعلام مخزن).

### Tags

Self-Organizing Map, SOM, Kohonen map, unsupervised learning, BMU, neighbourhood update, V-shaped data, prototypes, machine learning, نقشه خودسازمانده, یادگیری بدون نظارت, واحد برنده

### Playlist

Self-Organizing Maps (SOM) | نقشه‌های خودسازمان‌ده

### Subtitle (SRT)

- **Path:** `video-production/som/videos/01-som-fundamentals-v-example/subtitles.fa.srt`
- **Format:** SubRip (.srt)، UTF-8
- **Sync check:** هم‌زمان با ویدیو است؛ آخرین cue در 00:04:48,600 پایان می‌یابد (مدت ویدیو 289 s). کدگذاری صحیح است. هیچ مشکل زمان‌بندی یا کدگذاری مشاهده نشد.

### Thumbnail

- **Recommended timestamp:** `00:04:20` (260 s)
- **Rationale:** نمایش سه پنل «اولیه · میانی · نهایی» که زنجیرهٔ یازده‌گرهی را در حال تطبیق با دادهٔ V‌شکل نشان می‌دهد؛ تصویری و گویا برای بندانگشتی. متن کوچک و دیاگرام کامل است.
- **Alternative:** `00:02:33` (153 s) — نمایش دادهٔ V‌شکل و شروع زنجیره.

### Warnings / issues

هیچ مشکلی مشاهده نشد. ویدیو بدون صدا است.

---

## 2. Python Implementation of the V-Shaped SOM

**Video file (not stored in repo; upload to Aparat):** `02-som-python-v-example.mp4`
**Duration:** 3:35 (215 s) · 1920×1080 · 30 fps · H.264 · بدون صدا

### Title

پیاده‌سازی پایتون SOM برای دادهٔ V‌شکل

### Description

ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که پیاده‌سازی پایتون SOM یک‌بعدی را روی دادهٔ V‌شکل خط‌به‌خط توضیح می‌دهد: تولید داده، زنجیرهٔ افقی اولیه با یازده پیش‌نمونه در ارتفاع 0.5، تفاوت Xv و M0_v و node_v، انتخاب BMU، برنامهٔ کاهش نرخ یادگیری و شعاع، ماسک همسایگی شعاعی و به‌روزرسانی نمایه‌ای در NumPy.

صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html
مخزن درس: https://github.com/fum-cs/mfds
منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد (CC0 طبق اعلام مخزن).

### Tags

SOM Python, NumPy, Self-Organizing Map implementation, online learning, hard-radius neighbourhood, BMU argmin, V-shaped data, MFDS, پیاده‌سازی پایتون, نقشه خودسازمانده, کد نومپی

### Playlist

Self-Organizing Maps (SOM) | نقشه‌های خودسازمان‌ده

### Subtitle (SRT)

- **Path:** `video-production/som/videos/02-som-python-v-example/subtitles.fa.srt`
- **Format:** SubRip (.srt)، UTF-8
- **Sync check:** هم‌زمان؛ آخرین cue در 00:03:34,600 (مدت 215 s). بدون مشکل زمان‌بندی یا کدگذاری.

### Thumbnail

- **Recommended timestamp:** `00:03:18` (198 s)
- **Rationale:** نمایش snapshots و زنجیرهٔ آموزش‌دیده روی دادهٔ V‌شکل؛ شامل کد و نمودار است و موضوع را فوراً منتقل می‌کند.
- **Alternative:** `00:01:59` (119 s) — نمایش ماسک همسایگی و به‌روزرسانی.

### Warnings / issues

هیچ مشکلی مشاهده نشد. ویدیو بدون صدا است.

---

## 3. Two-Dimensional SOM and the Gaussian Neighbourhood

**Video file (not stored in repo; upload to Aparat):** `03-som-2d-gaussian-mesh.mp4`
**Duration:** 3:37 (217 s) · 1920×1080 · 30 fps · H.264 · بدون صدا

### Title

SOM دوبعدی و همسایگی گاوسی

### Description

ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) دربارهٔ SOM دوبعدی با شبکهٔ ۵ در ۵ و همسایگی گاوسی. تابع وزن گاوسی تعریف می‌شود، با همسایگی شعاعی سخت مقایسه می‌شود، برنامهٔ کاهش آلفا و سیگما توضیح داده می‌شود و گسترش مش از مربع مرکزی 0.4 تا 0.6 روی ۲۲۰ نقطه در مربع واحد با کد دقیق نشان داده می‌شود.

صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html
مخزن درس: https://github.com/fum-cs/mfds
منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد (CC0 طبق اعلام مخزن).

### Tags

Self-Organizing Map, 2D SOM, Gaussian neighbourhood, neighbourhood function, map space, mesh, alpha schedule, sigma schedule, MFDS, نقشه خودسازمانده دوبعدی, همسایگی گاوسی, پهنای همسایگی

### Playlist

Self-Organizing Maps (SOM) | نقشه‌های خودسازمان‌ده

### Subtitle (SRT)

- **Path:** `video-production/som/videos/03-som-2d-gaussian-mesh/subtitles.fa.srt`
- **Format:** SubRip (.srt)، UTF-8
- **Sync check:** هم‌زمان؛ آخرین cue در 00:03:36,400 (مدت 217 s). بدون مشکل زمان‌بندی یا کدگذاری.

### Thumbnail

- **Recommended timestamp:** `00:03:26` (206 s)
- **Rationale:** نمایش سه پنل «اولیه · بعد از دورهٔ ۱۸ · نهایی» که گسترش مش را نشان می‌دهد؛ گویا و رنگی.
- **Alternative:** `00:01:29` (89 s) — تعریف تابع وزن گاوسی.

### Warnings / issues

هیچ مشکلی مشاهده نشد. ویدیو بدون صدا است.

---

## 4. Python Implementation of the Two-Dimensional SOM

**Video file (not stored in repo; upload to Aparat):** `04-som-python-2d-example.mp4`
**Duration:** 3:11 (191 s) · 1920×1080 · 30 fps · H.264 · بدون صدا

### Title

پیاده‌سازی پایتون SOM دوبعدی

### Description

ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که پیاده‌سازی پایتون SOM دوبعدی با همسایگی گاوسی را توضیح می‌دهد: شبکهٔ ۵ در ۵ و مش اولیه از 0.4 تا 0.6، تابع som_gaussian، انتخاب BMU، برنامهٔ آلفا و سیگما، وزن‌های فاصلهٔ نقشه و به‌روزرسانی برداری در NumPy روی اجرای واقعی آموزش.

صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html
مخزن درس: https://github.com/fum-cs/mfds
منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد (CC0 طبق اعلام مخزن).

### Tags

SOM Python, Gaussian neighbourhood code, som_gaussian, NumPy, map distance, sigma schedule, alpha schedule, MFDS, پیاده‌سازی پایتون, همسایگی گاوسی, کد نومپی

### Playlist

Self-Organizing Maps (SOM) | نقشه‌های خودسازمان‌ده

### Subtitle (SRT)

- **Path:** `video-production/som/videos/04-som-python-2d-example/subtitles.fa.srt`
- **Format:** SubRip (.srt)، UTF-8
- **Sync check:** هم‌زمان؛ آخرین cue در 00:03:10,400 (مدت 191 s). بدون مشکل زمان‌بندی یا کدگذاری.

### Thumbnail

- **Recommended timestamp:** `00:03:00` (180 s)
- **Rationale:** اسلاید مقایسهٔ همسایگی گاوسی و شعاعی با فرمول و کد؛ گویا و کامل. (تصویر کمتر رنگی است.)
- **Alternative:** `00:02:32` (152 s) — به‌روزرسانی برداری با نمودار مش.

### Warnings / issues

هیچ مشکلی مشاهده نشد. ویدیو بدون صدا است.

---

## 5. Colour Organization with a Two-Dimensional SOM

**Video file (not stored in repo; upload to Aparat):** `05-som-colour-organization.mp4`
**Duration:** 3:19 (199 s) · 1920×1080 · 30 fps · H.264 · بدون صدا

### Title

سازمان‌دهی رنگ‌ها با SOM دوبعدی

### Description

ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که یک SOM دوبعدی ۱۲ در ۱۲ را روی ۵۰۰ نمونهٔ رنگ RGB آموزش می‌دهد: بردارهای RGB در فضای سه‌بعدی، نقشهٔ اولیهٔ تصادفی، یادگیری با همسایگی شعاعی، سازمان‌دهی نهایی رنگ‌ها و مرور کوتاه کد پایتون شامل C.reshape(12, 12, 3) و نمایش بدون درهم‌آمیزی.

صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html
مخزن درس: https://github.com/fum-cs/mfds
منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد (CC0 طبق اعلام مخزن).

### Tags

Self-Organizing Map, RGB colours, colour organization, 12x12 map, 12×12 SOM, NumPy reshape, unsupervised learning, MFDS, نقشه خودسازمانده, سازمان‌دهی رنگ, فضای RGB

### Playlist

Self-Organizing Maps (SOM) | نقشه‌های خودسازمان‌ده

### Subtitle (SRT)

- **Path:** `video-production/som/videos/05-som-colour-organization/subtitles.fa.srt`
- **Format:** SubRip (.srt)، UTF-8
- **Sync check:** هم‌زمان؛ آخرین cue در 00:03:18,800 (مدت 199 s). بدون مشکل زمان‌بندی یا کدگذاری.

### Thumbnail

- **Recommended timestamp:** `00:02:23` (143 s)
- **Rationale:** نمایش نقشهٔ رنگی نهایی ۱۲×۱۲؛ بسیار گویا و رنگی برای بندانگشتی.
- **Alternative:** `00:00:57` (57 s) — نقشهٔ اولیهٔ تصادفی.

### Warnings / issues

هیچ مشکلی مشاهده نشد. ویدیو بدون صدا است.

---

## 6. LVQ Fundamentals: Prototype-Based Classification

**Video file (not stored in repo; upload to Aparat):** `01-lvq-fundamentals.mp4`
**Duration:** 3:20 (200 s) · 1920×1080 · 30 fps · H.264 · بدون صدا

### Title

مبانی LVQ: طبقه‌بندی مبتنی بر پیش‌نمونه

### Description

ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که یادگیری بردار کوانتیزاسیون را به‌عنوان یک روش طبقه‌بندی با نظارت معرفی می‌کند: پیش‌نمونه‌ها، طبقه‌بندی با نزدیک‌ترین پیش‌نمونه، میانگین کلاس، مرزهای Voronoi، و قواعد به‌روزرسانی جذب/دفع LVQ1. سپس یک گام به‌روزرسانی، تکامل آموزش، و مقایسهٔ NCM، K-means و LVQ1 روی مسئلهٔ مخلوط سه‌کلاسه نشان داده می‌شود.

صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.html
مخزن درس: https://github.com/fum-cs/mfds
منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد.

### Tags

Learning Vector Quantization, LVQ, supervised learning, prototype, nearest prototype, Voronoi, classification, machine learning, یادگیری بردار کوانتیزاسیون, یادگیری با نظارت, پیش‌نمونه

### Playlist

Learning Vector Quantization (LVQ) | یادگیری کوانتیزه‌سازی برداری

### Subtitle (SRT)

- **Path:** `video-production/lvq/videos/01-lvq-fundamentals/subtitles.fa.srt`
- **Format:** SubRip (.srt)، UTF-8
- **Sync check:** هم‌زمان؛ آخرین cue در 00:03:19,400 (مدت 200 s). بدون مشکل زمان‌بندی یا کدگذاری.

### Thumbnail

- **Recommended timestamp:** `00:02:40` (160 s)
- **Rationale:** اسلاید «تکامل آموزش» با نمودار پراکندگی رنگی و پیش‌نمونه‌ها؛ گویا و رنگی.
- **Alternative:** `00:02:00` (120 s) — اسلاید قواعد به‌روزرسانی LVQ با فرمول‌های جذب/دفع.

### Warnings / issues

پروژهٔ اصلی برای این ویدیو یک زمان بندانگشتی `thumb_time = 100 s` تعیین کرده بود که در آن لحظه اسلاید گذار (تقریباً خالی) نمایش داده می‌شود و برای بندانگشتی مناسب نیست. بنابراین زمان 00:02:40 (160 s) توصیه می‌شود. ویدیو بدون صدا است.

---

## 7. LVQ Python Implementation

**Video file (not stored in repo; upload to Aparat):** `02-lvq-python-implementation.mp4`
**Duration:** 3:00 (180 s) · 1920×1080 · 30 fps · H.264 · بدون صدا

### Title

پیاده‌سازی پایتون LVQ

### Description

ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که پیاده‌سازی پایتون LVQ1 را خط‌به‌خط توضیح می‌دهد: تولید داده، استانداردسازی، NCM، پیش‌نمونه‌های K-means، حلقهٔ به‌روزرسانی LVQ1، پیش‌بینی، اجرای آموزش و نتایج.

صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.html
مخزن درس: https://github.com/fum-cs/mfds
منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد.

### Tags

LVQ Python, NumPy, prototype classification, LVQ1, online learning, پیاده‌سازی پایتون, یادگیری بردار کوانتیزاسیون, پیش‌نمونه, K-means, LVQ1 update

### Playlist

Learning Vector Quantization (LVQ) | یادگیری کوانتیزه‌سازی برداری

### Subtitle (SRT)

- **Path:** `video-production/lvq/videos/02-lvq-python-implementation/subtitles.fa.srt`
- **Format:** SubRip (.srt)، UTF-8
- **Sync check:** هم‌زمان؛ آخرین cue در 00:02:59,400 (مدت 180 s). بدون مشکل زمان‌بندی یا کدگذاری.

### Thumbnail

- **Recommended timestamp:** `00:01:30` (90 s)
- **Rationale:** اسلاید «حلقهٔ به‌روزرسانی LVQ1» با کد پایتون و توضیح جذب/دفع؛ گویا.
- **Alternative:** `00:02:10` (130 s) — اجرای آموزش و نتایج.

### Warnings / issues

هیچ مشکلی مشاهده نشد. ویدیو بدون صدا است.

---

## General notes

- همهٔ هفت ویدیو بدون صدا (فقط جریان تصویری H.264) هستند؛ هیچ ادعایی دربارهٔ گفتار یا صدا نشده است.
- زیرنویس‌های فارسی به‌صورت فایل SRT با کدگذاری UTF-8 و زمان‌بندی صحیح ارائه شده‌اند. فایل Markdown روایت کامل (narration-fa.md) جایگزین زیرنویس نیست.
- فایل‌های SRT در مخزن در مسیر `video-production/{som,lvq}/videos/<slug>/subtitles.fa.srt` قرار دارند و مستقیماً قابل بارگذاری هستند.
- هیچ فایل ویدیو، زیرنویس یا پروژه‌ای در این فرآیند تغییر نکرده است.
- بندانگشتی‌ها ایجاد نشده‌اند؛ بارگذار باید فریم توصیه‌شده را از ویدیوی اصلی انتخاب کند.