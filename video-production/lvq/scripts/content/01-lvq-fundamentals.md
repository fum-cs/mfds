# LVQ Fundamentals: Prototype-Based Classification (01-lvq-fundamentals)

## Scene `title` (0–8 s)

**English slide text**

- Learning Vector Quantization
- Supervised prototype-based classification

**Persian subtitles**

- `000.5–003.5` LVQ یک روش طبقه‌بندی با نظارت است که روی پیش‌نمونه‌ها بنا شده است.
- `003.7–007.5` در این ویدیو LVQ را به خانوادهٔ روش‌های مبتنی بر پیش‌نمونه وصل می‌کنیم.

## Scene `motivation` (8–30 s)

**English slide text**

- Why prototype-based classification?
- Represent each class by labelled prototypes

**Persian subtitles**

- `008.4–013.0` هر کلاس را با مجموعهٔ کوچکی از پیش‌نمونه‌های برچسب‌دار نمایش می‌دهیم.
- `013.2–018.6` یک مشاهدهٔ جدید به کلاس نزدیک‌ترین پیش‌نمونهٔ خودش اختصاص می‌یابد.
- `018.8–024.0` این کار دادهٔ آموزش را فشرده می‌کند و طبقه‌بند سریع و قابل فهم می‌سازد.
- `024.2–029.4` این ایدهٔ مشترک VQ، SOM و روش‌های مبتنی بر پیش‌نمونه است.

## Scene `npc-rule` (30–55 s)

**English slide text**

- Nearest-prototype classifier
- Assign the label of the closest prototype

**Persian subtitles**

- `030.4–036.0` با K ضربدر R پیش‌نمونهٔ برچسب‌دار، هر کدام با یک برچسب کلاس.
- `036.2–042.0` نقطهٔ x به برچسب نزدیک‌ترین پیش‌نمونه در فضای ویژگی طبقه‌بندی می‌شود.
- `042.2–048.0` این قاعدهٔ نزدیک‌ترین پیش‌نمونه است.
- `048.2–054.4` هستهٔ مشترک NCM، پیش‌نمونه‌های K-means و LVQ است.

## Scene `ncm` (55–80 s)

**English slide text**

- Nearest Class Mean (NCM)
- One prototype per class: the class mean

**Persian subtitles**

- `055.4–061.0` NCM از یک پیش‌نمونه به ازای هر کلاس استفاده می‌کند.
- `061.2–067.0` پیش‌نمونه در میانگین کلاس قرار می‌گیرد.
- `067.2–073.0` این روش شفاف و قابل فهم است.
- `073.2–079.4` اما یک نقطه به ازای هر کلاس وقتی کلاس چندوجهی است بسیار ساده است.

## Scene `voronoi` (80–100 s)

**English slide text**

- Voronoi cells and decision boundaries
- Each prototype owns a region

**Persian subtitles**

- `080.4–086.0` هر پیش‌نمونه یک سلول Voronoi دارد.
- `086.2–092.0` مجموعهٔ نقاطی که به آن نزدیک‌ترند تا به هر پیش‌نمونهٔ دیگر.
- `092.2–099.4` یک ناحیهٔ کلاس، اجتماع سلول‌هایی با آن برچسب است.

## Scene `lvq-rules` (100–130 s)

**English slide text**

- LVQ update rules
- Attract when classes agree, repel when they disagree

**Persian subtitles**

- `100.4–106.0` LVQ1 از پیش‌نمونه‌های برچسب‌دار شروع می‌کند.
- `106.2–112.0` وقتی نقطه و پیش‌نمونه کلاس یکسانی دارند، پیش‌نمونه به سمت نقطه حرکت می‌کند.
- `112.2–118.0` وقتی متفاوت‌اند، دور می‌شود.
- `118.2–124.0` نرخ یادگیری به سمت صفر کاهش می‌یابد.
- `124.2–129.4` فقط برنده در LVQ1 به‌روز می‌شود.

## Scene `single-step` (130–155 s)

**English slide text**

- One LVQ update step
- Winner moves toward or away from x

**Persian subtitles**

- `130.4–136.0` یک نقطهٔ آموزشی x انتخاب می‌شود.
- `136.2–142.0` نزدیک‌ترین پیش‌نمونه برنده می‌شود.
- `142.2–148.0` بسته به برچسب‌ها، برنده به سمت x حرکت یا از آن دور می‌شود.
- `148.2–154.4` فقط برنده در LVQ1 به‌روز می‌شود.

## Scene `training` (155–180 s)

**English slide text**

- Training evolution
- Prototypes move away from boundaries

**Persian subtitles**

- `155.4–161.0` تکرار به‌روزرسانی پیش‌نمونه‌ها را از مرزها دور می‌کند.
- `161.2–167.0` و از پیش‌نمونه‌های کلاس رقیب.
- `167.2–173.0` میانهٔ فاصلهٔ هر پیش‌نمونه تا نزدیک‌ترین پیش‌نمونهٔ دشمن رشد می‌کند.
- `173.2–179.4` این همان اثری است که LVQ برای آن طراحی شده است.

## Scene `comparison` (180–195 s)

**English slide text**

- Comparison: NCM vs K-means vs LVQ
- Training and test errors

**Persian subtitles**

- `180.4–186.0` NCM، K-means با پنج پیش‌نمونه و LVQ1 مقایسه می‌شوند.
- `186.2–191.0` بر اساس خطای آموزش و آزمون.
- `191.2–194.4` خطای آزمون معیار صادقانه است.

## Scene `summary` (195–200 s)

**English slide text**

- Summary
- LVQ: supervised, label-aware prototype adaptation

**Persian subtitles**

- `195.4–199.4` LVQ با نظارت است و به برچسب‌ها حساس است.

