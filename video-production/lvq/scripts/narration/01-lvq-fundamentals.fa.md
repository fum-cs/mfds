# Persian narration script — Video 1: LVQ Fundamentals: Prototype-Based Classification

- **Video:** 1
- **Title:** LVQ Fundamentals: Prototype-Based Classification
- **Language:** Persian
- **Total duration:** 3:20 (200 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — LVQ Fundamentals: Prototype-Based Classification

**Approx. time:** 0:00–0:08 (0–8 s, 8 s)

یادگیری بردار کوانتیزاسیون یک روش طبقه‌بندی با نظارت است که روی پیش‌نمونه‌ها بنا شده است. در این ویدیوی اول، LVQ را به خانوادهٔ بزرگ‌تر روش‌های مبتنی بر پیش‌نمونه وصل می‌کنیم: کوانتیزاسیون برداری، نقشهٔ خودسازمانده و طبقه‌بندی با نزدیک‌ترین میانگین.

## Scene 2 — `motivation` — Why prototype-based classification?

**Approx. time:** 0:08–0:30 (8–30 s, 22 s)

ایده ساده است: هر کلاس را با مجموعهٔ کوچکی از پیش‌نمونه‌های برچسب‌دار نمایش می‌دهیم. یک مشاهدهٔ جدید به کلاس نزدیک‌ترین پیش‌نمونهٔ خودش اختصاص می‌یابد. این کار دادهٔ آموزش را به چند نقطهٔ نماینده فشرده می‌کند و یک طبقه‌بند سریع و قابل فهم می‌سازد.

## Scene 3 — `npc-rule` — Nearest-prototype classifier

**Approx. time:** 0:30–0:55 (30–55 s, 25 s)

با K ضربدر R پیش‌نمونهٔ برچسب‌دار، که هر کدام یک برچسب کلاس دارند، یک نقطهٔ x به برچسب نزدیک‌ترین پیش‌نمونه در فضای ویژگی طبقه‌بندی می‌شود. این قاعدهٔ نزدیک‌ترین پیش‌نمونه است و هستهٔ مشترک NCM، پیش‌نمونه‌های K-means و LVQ است.

## Scene 4 — `ncm` — Nearest Class Mean (NCM)

**Approx. time:** 0:55–1:20 (55–80 s, 25 s)

میانگین کلاس (NCM) از یک پیش‌نمونه به ازای هر کلاس استفاده می‌کند که در میانگین کلاس قرار می‌گیرد. این روش شفاف و قابل فهم است، اما یک نقطه به ازای هر کلاس وقتی کلاس چندوجهی یا شکل نامنظمی دارد بسیار ساده‌انگارانه است.

## Scene 5 — `voronoi` — Voronoi cells and decision boundaries

**Approx. time:** 1:20–1:40 (80–100 s, 20 s)

هر پیش‌نمونه یک سلول Voronoi دارد: مجموعهٔ نقاطی که به آن نزدیک‌ترند تا به هر پیش‌نمونهٔ دیگر. یک ناحیهٔ کلاس، اجتماع سلول‌هایی با آن برچسب است. مرز تکه‌ای خطی است و کاملاً با جایگاه پیش‌نمونه‌ها تعیین می‌شود.

## Scene 6 — `lvq-rules` — LVQ update rules

**Approx. time:** 1:40–2:10 (100–130 s, 30 s)

LVQ1 از پیش‌نمونه‌های برچسب‌دار شروع می‌کند و آن‌ها را با استفاده از برچسب‌های مشاهده‌های منفرد به‌روز می‌کند. وقتی نقطه و نزدیک‌ترین پیش‌نمونه کلاس یکسانی دارند، پیش‌نمونه به سمت نقطه حرکت می‌کند. وقتی متفاوت‌اند، دور می‌شود. نرخ یادگیری به سمت صفر کاهش می‌یابد.

## Scene 7 — `single-step` — One LVQ update step

**Approx. time:** 2:10–2:35 (130–155 s, 25 s)

اینجا یک به‌روزرسانی واقعی LVQ را می‌بینیم. یک نقطهٔ آموزشی x انتخاب می‌شود، نزدیک‌ترین پیش‌نمونه برنده می‌شود، و بسته به اینکه برچسب‌ها یکسان‌اند یا نه، آن پیش‌نمونه به سمت x حرکت یا از آن دور می‌شود. در LVQ1 فقط برنده حرکت می‌کند.

## Scene 8 — `training` — Training evolution

**Approx. time:** 2:35–3:00 (155–180 s, 25 s)

تکرار این به‌روزرسانی پیش‌نمونه‌ها را از مرزهای تصمیم و از پیش‌نمونه‌های کلاس رقیب دور می‌کند. میانهٔ فاصلهٔ هر پیش‌نمونه تا نزدیک‌ترین پیش‌نمونهٔ دشمن رشد می‌کند که دقیقاً همان اثری است که LVQ برای آن طراحی شده است.

## Scene 9 — `comparison` — Comparison: NCM vs K-means vs LVQ

**Approx. time:** 3:00–3:15 (180–195 s, 15 s)

روی مسئلهٔ مخلوط سه‌کلاسه، NCM، K-means با پنج پیش‌نمونه به ازای هر کلاس و LVQ1 بر اساس خطای آموزش و آزمون مقایسه می‌شوند. LVQ تضمین نمی‌کند که در هر تقسیم بهبود یابد؛ خطای آزمون معیار صادقانه است.

## Scene 10 — `summary` — Summary

**Approx. time:** 3:15–3:20 (195–200 s, 5 s)

LVQ با نظارت است و به برچسب‌ها حساس است. آن روی نمایش پیش‌نمونهٔ مشترک VQ و SOM بنا شده، اما برخلاف SOM هیچ شبکه یا همکاری همسایگی استفاده نمی‌کند و برخلاف VQ از برچسب‌ها استفاده می‌کند. K-means یک مقداردهی اولیهٔ مفید است، نه یک گام اجباری.

