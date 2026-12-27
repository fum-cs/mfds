# Hierarchical Clustering (01-hierarchical-clustering)

## Scene `title` (0.0–15.22 s)

**English slide text**

- Hierarchical Clustering
- Nested partitions and dendrograms

**Persian subtitles**

- `000.9–007.6` خوشه‌بندی سلسله‌مراتبی یک دنبالهٔ تو در تو از افرازها می‌سازد.
- `008.0–014.5` و آن را به‌صورت دندروگرام نمایش می‌دهد.

## Scene `motivation` (15.22–36.8 s)

**English slide text**

- Why hierarchy?
- One partition can hide structure; a dendrogram shows a family

**Persian subtitles**

- `015.4–019.5` وقتی تعداد گروه‌ها از پیش مشخص نیست، یک افراز واحد می‌تواند ساختار را پنهان کند.
- `019.6–024.9` خوشه‌بندی سلسله‌مراتبی یک خانوادهٔ تو در تو از افرازها می‌سازد.
- `025.0–030.3` پس تحلیل‌گر چند مقدار مختلف K را بدون اجرای دوباره بررسی می‌کند.
- `030.4–036.6` دندروگرام کل این خانواده را یک‌جا نشان می‌دهد.

## Scene `agglomerative` (36.8–55.62 s)

**English slide text**

- Agglomerative (bottom-up)
- N singletons -> N-1 merges -> one cluster

**Persian subtitles**

- `037.0–041.0` خوشه‌بندی تجمعی یک روش پایین به بالا است.
- `041.1–045.2` با N خوشهٔ تک‌عضوی شروع می‌کند.
- `045.2–049.4` در هر مرحله دو خوشهٔ نزدیک‌ترین را ادغام می‌کند.
- `049.4–055.5` پس از N منهای یک ادغام همهٔ مشاهده‌ها در یک خوشه‌اند.

## Scene `divisive` (55.62–76.12 s)

**English slide text**

- Divisive (top-down)
- One cluster -> repeated splits

**Persian subtitles**

- `055.9–062.5` خوشه‌بندی تقسیمی برعکس کار می‌کند: بالا به پایین.
- `062.6–069.3` با یک خوشهٔ حاوی همهٔ مشاهده‌ها شروع می‌کند.
- `069.4–075.8` در هر مرحله یک خوشه را به دو خوشه تقسیم می‌کند.

## Scene `dendrogram` (76.12–99.9 s)

**English slide text**

- Reading a dendrogram
- Leaves, merges, heights, horizontal cuts

**Persian subtitles**

- `076.4–082.1` در دندروگرام، برگ‌ها مشاهده‌ها و گره‌های داخلی ادغام‌ها هستند.
- `082.2–088.0` ارتفاع یک گره ناهمسانی ادغام دو فرزندش است.
- `088.1–094.0` یک برش افقی یک افراز می‌دهد.
- `094.1–099.7` برش پایین‌تر خوشه‌های بیشتر و کوچک‌تر می‌دهد.

## Scene `linkage` (99.9–131.6 s)

**English slide text**

- Linkage criteria
- Single, complete, group average

**Persian subtitles**

- `100.2–106.2` پیوند تک از کمترین ناهمسانی بین‌خوشه‌ای استفاده می‌کند.
- `106.4–112.6` پیوند کامل از بیشترین ناهمسانی استفاده می‌کند.
- `112.7–118.9` پیوند میانگین گروهی میانگین همهٔ ناهمسانی‌ها را می‌گیرد.
- `119.0–125.3` پیوند تک می‌تواند گروه‌ها را زنجیر کند.
- `125.4–131.3` پیوند کامل خوشه‌های فشرده را ترجیح می‌دهد.

## Scene `bridge` (131.6–152.34 s)

**English slide text**

- Compare linkages on one data set
- Three groups plus a bridge

**Persian subtitles**

- `131.8–136.2` همان داده برای هر سه پیوند: سه گروه فشرده به‌علاوهٔ یک پل.
- `136.3–140.8` پیوند تک پل را زود ادغام می‌کند.
- `140.9–145.4` پیوند کامل و میانگین گروهی در برابر زنجیره‌سازی مقاوم‌اند.
- `145.5–152.2` گروه‌های فشرده را جدا نگه می‌دارند.

## Scene `invariance` (152.34–168.88 s)

**English slide text**

- Scale invariance
- Single and complete: yes; group average: not always

**Persian subtitles**

- `152.6–159.0` پیوند تک و کامل فقط به ترتیب ناهمسانی‌ها وابسته‌اند.
- `159.1–165.6` یک تبدیل یکنواخت اکید ترتیب ادغام آن‌ها را حفظ می‌کند.
- `165.7–168.6` میانگین گروهی این ویژگی را ندارد.

## Scene `macnaughton` (168.88–193.98 s)

**English slide text**

- Macnaughton-Smith divisive
- A nested top-down split

**Persian subtitles**

- `169.2–177.2` الگوریتم تقسیمی مک‌ناتن–اسمیت وابستگی به مقداردهی اولیه را حذف می‌کند.
- `177.4–185.6` دورترین مشاهده را انتخاب و گروه جدید را با آن شروع می‌کند.
- `185.8–193.7` نتیجه به‌ساختار تو در تو است.

## Scene `images_intro` (193.98–201.8 s)

**English slide text**

- Applied example: images
- Nine photographs, no labels

**Persian subtitles**

- `194.1–197.9` حالا یک کاربرد: نه عکس، سه گل، سه اقیانوس، سه ببر.
- `198.0–201.6` هدف بازیابی سه گروه فقط از روی پیکسل‌ها، بدون برچسب.

## Scene `images_features` (201.8–217.54 s)

**English slide text**

- Feature representation
- Mean CIELAB colour per image

**Persian subtitles**

- `202.0–207.1` هر عکس به یک بردار ویژگی تبدیل می‌شود.
- `207.2–212.3` عکس به CIELAB تبدیل می‌شود و بردار میانگین رنگ استفاده می‌شود.
- `212.4–217.3` نام فایل‌ها هرگز به‌عنوان ویژگی استفاده نمی‌شوند.

## Scene `images_ward` (217.54–241.12 s)

**English slide text**

- Ward dendrogram of images
- Cut at three clusters recovers the series

**Persian subtitles**

- `217.8–223.4` پیوند وارد بر این نه بردار ویژگی اعمال می‌شود.
- `223.6–229.3` خوشه‌ها را بر اساس کمترین افزایش در مجموع مربعات درون‌خوشه‌ای ادغام می‌کند.
- `229.4–235.2` دندروگرام تاریخچهٔ ادغام‌ها را نشان می‌دهد.
- `235.3–240.9` برش در سه خوشه هر سه دسته را دقیقاً بازیابی می‌کند.

## Scene `tumor` (241.12–263.3 s)

**English slide text**

- Tumour microarray connection
- Nested family when K is uncertain

**Persian subtitles**

- `241.5–250.0` در دادهٔ ریزآرایهٔ تومور، تعداد گروه‌ها اغلب نامشخص است.
- `250.2–258.9` K-means با Kهای مختلف یک خانوادهٔ تو در تو نمی‌دهد.
- `259.0–262.9` دندروگرام یک خانوادهٔ تو در تو فراهم می‌کند.

## Scene `summary` (263.3–290.6 s)

**English slide text**

- Summary
- N-1 merges; dendrogram; cuts choose K

**Persian subtitles**

- `263.7–272.4` خوشه‌بندی تجمعی N منهای یک ادغام انجام می‌دهد.
- `272.6–281.5` دندروگرام به‌خاطر یکنواختی ارتفاع‌های ادغام خوانا است.
- `281.7–290.2` خوشه‌بندی سلسله‌مراتبی یک خانوادهٔ تو در تو می‌دهد.

