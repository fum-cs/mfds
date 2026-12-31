# Hierarchical Clustering (01-hierarchical-clustering)

## Scene `title` (0.0–11.96 s)

**Slide text**

- Hierarchical Clustering
- Nested partitions and dendrograms

**Persian subtitles**

- `000.6–005.5` خوشه‌بندی سلسله‌مراتبی دنباله‌ای تو در تو از افرازها می‌سازد.
- `005.8–010.4` نتیجه را به صورت دندروگرام نمایش می‌دهد.

## Scene `motivation` (11.96–28.97 s)

**Slide text**

- Why hierarchy?
- One partition can hide structure

**Persian subtitles**

- `012.4–020.1` یک افراز واحد می‌تواند ساختار مفید را پنهان کند.
- `020.5–027.4` دندروگرام خانواده‌ای کامل از افرازها را نشان می‌دهد.

## Scene `paradigms` (28.97–49.98 s)

**Slide text**

- Two paradigms
- Agglomerative vs divisive

**Persian subtitles**

- `029.5–039.1` خوشه‌بندی تجمعی از پایین به بالاست.
- `039.6–048.2` خوشه‌بندی تقسیمی از بالا به پایین است.

## Scene `section_agglomerative` (49.98–52.48 s)

**Slide text**

- Agglomerative clustering
- Bottom-up merging

**Persian subtitles**


## Scene `dendrogram` (52.48–75.05 s)

**Slide text**

- Reading a dendrogram
- Leaves, merges, heights, cuts

**Persian subtitles**

- `053.0–063.4` برگ‌ها مشاهده‌ها هستند؛ ارتفاع گره، فاصلهٔ دو خوشه در زمان ادغام آن‌ها را نشان می‌دهد.
- `063.9–073.2` یک برش افقی یک افراز تولید می‌کند.

## Scene `linkage` (75.05–111.05 s)

**Slide text**

- Linkage criteria
- Single, complete, group average

**Persian subtitles**

- `075.5–085.0` دو خوشه G و H داریم؛ هر جفت میان آن‌ها یک فاصله دارد.
- `085.5–093.0` پیوند تک از کمترین جفت میان خوشه‌ها استفاده می‌کند.
- `093.5–101.0` پیوند کامل از بیشترین جفت میان خوشه‌ها استفاده می‌کند.
- `101.5–109.0` میانگین گروهی از میانگین همهٔ جفت‌های میان دو خوشه استفاده می‌کند.

## Scene `sixobs` (111.05–134.27 s)

**Slide text**

- Single linkage
- A=0 B=1 C=3 D=8 E=9 F=15

**Persian subtitles**

- `111.6–122.3` شش نقطه روی یک خط؛ فاصله قدر مطلق تفاضل است.
- `122.8–132.3` پیوند تک ابتدا A-B و D-E را ادغام می‌کند، سپس C را در ارتفاع ۲.

## Scene `sixobs_title_complete` (134.27–136.27 s)

**Slide text**

- Complete linkage
- Same six observations

**Persian subtitles**


## Scene `sixobs_complete` (136.27–151.34 s)

**Slide text**

- Complete linkage
- A=0 B=1 C=3 D=8 E=9 F=15

**Persian subtitles**

- `136.6–143.4` پیوند کامل نیز با A-B و D-E شروع می‌کند.
- `143.8–149.8` C در ارتفاع ۳ به خوشه A-B می‌پیوندد.

## Scene `sixobs_linkage` (151.34–167.96 s)

**Slide text**

- Linkage on A,B versus C
- min=2, max=3, avg=2.5

**Persian subtitles**

- `151.7–159.2` پیوند تک مقدار ۲ و پیوند کامل مقدار ۳ می‌دهد.
- `159.7–166.4` میانگین گروهی مقدار ۲٫۵ می‌دهد.

## Scene `zmatrices` (167.96–193.65 s)

**Slide text**

- SciPy linkage matrix Z
- Four columns explained

**Persian subtitles**

- `168.6–180.4` هر سطر Z با یک ادغام روی خط مطابقت دارد.
- `181.0–191.6` اندیس‌های اصلی ۰ تا ۵ هستند؛ خوشه‌های جدید از ۶ شروع می‌شوند.

## Scene `bridge` (193.65–211.18 s)

**Slide text**

- Chaining effect
- Three groups plus a bridge

**Persian subtitles**

- `194.1–202.0` پیوند تک از طریق پل زنجیره می‌سازد.
- `202.4–209.5` پیوند کامل گروه‌ها را جدا نگه می‌دارد.

## Scene `section_divisive` (211.18–213.68 s)

**Slide text**

- Divisive clustering
- Top-down splitting

**Persian subtitles**


## Scene `divisive_topdown` (213.68–235.26 s)

**Slide text**

- Top-down idea
- One cluster to many

**Persian subtitles**

- `214.1–222.1` خوشه‌بندی تقسیمی با همه مشاهده‌ها در یک خوشه شروع می‌کند.
- `222.5–229.6` به صورت تکراری یک خوشه انتخاب‌شده را به دو خوشه تقسیم می‌کند.

## Scene `divisive_baseline` (235.26–258.04 s)

**Slide text**

- A simple baseline
- K-means with K=2

**Persian subtitles**

- `235.8–246.2` در هر تقسیم K-means با K برابر ۲ اعمال می‌شود.
- `246.8–256.1` مقداردهی اولیه و ارتفاع‌های غیر یکنواخت این روش را محدود می‌کنند.

## Scene `divisive_ms` (258.04–280.89 s)

**Slide text**

- Macnaughton-Smith
- Splinter-group procedure

**Persian subtitles**

- `258.6–269.1` G مشاهده‌های باقی‌مانده را نگه می‌دارد؛ H گروه جداشده است.
- `269.6–279.0` امتیاز میانگین فاصله تا G منهای میانگین فاصله تا H است.

## Scene `divisive_example` (280.89–311.07 s)

**Slide text**

- Divisive split example
- A=0 B=0.2 C=0.4 D=5 E=5.2 F=5.4

**Persian subtitles**

- `281.5–295.0` B و C به H منتقل می‌شوند؛ امتیازهای باقی‌مانده منفی هستند.
- `295.6–309.1` تقسیم نهایی: H برابر A,B,C و G برابر D,E,F است.

## Scene `advantages` (311.07–344.45 s)

**Slide text**

- Advantages and limitations
- Trade-offs of hierarchical clustering

**Persian subtitles**

- `311.6–327.4` مزایا: نیازی به K نیست، تو در تو، قابل تفسیر.
- `327.9–342.6` محدودیت‌ها: حریصانه، وابسته به مقیاس، O از N به توان ۲.

## Scene `summary` (344.45–371.24 s)

**Slide text**

- Summary
- Key ideas

**Persian subtitles**

- `345.1–357.4` ادغام‌های پایین به بالا در برابر تقسیم‌های بالا به پایین.
- `358.0–368.9` انتخاب پیوند کل سلسله‌مراتب را تغییر می‌دهد.

