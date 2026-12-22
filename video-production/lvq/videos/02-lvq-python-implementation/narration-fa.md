# Persian narration script — Video 2: LVQ Python Implementation

- **Video:** 2
- **Title:** LVQ Python Implementation
- **Language:** Persian
- **Total duration:** 3:00 (180 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — LVQ Python Implementation

**Approx. time:** 0:00–0:06 (0–6 s, 6 s)

در این ویدیو پیاده‌سازی پایتون LVQ1 را بررسی می‌کنیم و هر مرحلهٔ ریاضی را به کد اجرایی وصل می‌کنیم.

## Scene 2 — `setup` — Setup: data and standardization

**Approx. time:** 0:06–0:30 (6–30 s, 24 s)

ابتدا داده را تولید می‌کنیم: سه کلاس، دو ویژگی، صد نقطه به ازای هر کلاس، با ده مرکز خوشه به ازای هر کلاس و نویز گاوسی. ویژگی‌ها فقط با آمار آموزش استاندارد می‌شوند.

## Scene 3 — `ncm-code` — NCM prototype computation

**Approx. time:** 0:30–0:55 (30–55 s, 25 s)

میانگین کلاس یک میانگین حسابی به ازای هر کلاس محاسبه می‌کند. این ساده‌ترین پایه است و سه پیش‌نمونه می‌دهد.

## Scene 4 — `kmeans-code` — K-means prototypes

**Approx. time:** 0:55–1:20 (55–80 s, 25 s)

K-means به‌طور جداگانه در هر کلاس اجرا می‌شود و R مرکز به ازای هر کلاس می‌دهد. برچسب‌ها داده را تقسیم می‌کنند؛ K-means خودش بدون نظارت است.

## Scene 5 — `lvq-code` — LVQ1 update loop

**Approx. time:** 1:20–1:50 (80–110 s, 30 s)

LVQ1 آنلاین است: برای هر مشاهده، نزدیک‌ترین پیش‌نمونه را پیدا می‌کند. اگر برچسب‌ها یکسان باشند جذب و اگر متفاوت باشند دفع. نرخ یادگیری به صورت اپسیلون‌صفر تقسیم بر یک به‌اضافهٔ دوره کاهش می‌یابد.

## Scene 6 — `predict-code` — Prediction function

**Approx. time:** 1:50–2:10 (110–130 s, 20 s)

پیش‌بینی از فاصلهٔ اقلیدسی مربعی تا همهٔ پیش‌نمونه‌ها استفاده می‌کند و برچسب کلاس argmin را برمی‌گرداند.

## Scene 7 — `training-run` — Training run

**Approx. time:** 2:10–2:35 (130–155 s, 25 s)

با شروع از جایگاه‌های K-means، LVQ پیش‌نمونه‌ها را در صد و پنجاه دوره به‌روز می‌کند. پیش‌نمونه‌ها از مرزها دور می‌شوند.

## Scene 8 — `results` — Results and errors

**Approx. time:** 2:35–2:55 (155–175 s, 20 s)

خطاهای آموزش و آزمون برای NCM، K-means و LVQ1 مقایسه می‌شوند. میانهٔ فاصلهٔ هر پیش‌نمونه تا نزدیک‌ترین پیش‌نمونهٔ دشمن بعد از LVQ رشد می‌کند.

## Scene 9 — `summary` — Summary

**Approx. time:** 2:55–3:00 (175–180 s, 5 s)

خط لوله قابل تکرار است: داده، NCM، K-means، LVQ1 و پیش‌بینی همه در یک اسکریپت با seedهای ثابت.

