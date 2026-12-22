# Python Implementation of the Two-Dimensional SOM (04-som-python-2d-example)

## Scene `title` (0–7 s)

**English slide text**

- Python Implementation of the Two-Dimensional SOM
- From the Gaussian neighbourhood equation to som_gaussian()

**Persian subtitles**

- `000.5–003.6` در این ویدیو کد پایتون SOM دوبعدی با همسایگی گاوسی را خط‌به‌خط می‌خوانیم.
- `003.8–006.8` ساختار شبیه نسخهٔ شعاعی است، ولی بخش همسایگی متفاوت است.

## Scene `setup` (7–37 s)

**English slide text**

- Data and initial mesh
- 220 points · 5×5 map · initial mesh 0.4 to 0.6

**Persian subtitles**

- `007.4–013.2` داده ۲۲۰ نقطهٔ یکنواخت در مربع واحد است.
- `013.4–019.4` node_mesh با دو حلقه روی شاخص سطر و ستون ۲۵ مختصات ثابت می‌سازد.
- `019.6–025.6` پیش‌نمونه‌های اولیه از پنج مقدار مساوی بین 0.4 و 0.6 ساخته می‌شوند.
- `025.8–031.6` در ابتدا مش منظم است و هیچ اطلاعی از ابر داده ندارد.
- `031.8–036.4` این دو آرایه را نباید یکی گرفت: node_mesh مختصات نقشه و M0_mesh وزن‌هاست.

## Scene `gaussian_func` (37–67 s)

**English slide text**

- The som_gaussian function
- Defaults: epochs 35 · α 0.35→0.04 · σ 2.5→0.35 · total 7700

**Persian subtitles**

- `037.4–043.4` تابع وزن‌ها، مختصات نقشه، دوره‌ها، آلفا و سیگما و snapshots را می‌گیرد.
- `043.6–049.4` کپی گرفتن از M باعث می‌شود آرایهٔ اولیه دست‌نخورده بماند.
- `049.6–055.4` total برابر 35 ضربدر 220، یعنی 7700 به‌روزرسانی است.
- `055.6–061.6` دو حلقهٔ تو‌در‌تو دوره‌ها و نمونه‌های هر دوره را طی می‌کنند.
- `061.8–066.4` مقادیر پیش‌فرض تابع همان مقادیر مثال مش گاوسی‌اند.

## Scene `bmu_sched` (67–97 s)

**English slide text**

- BMU and the α, σ schedules
- progress = t / (total − 1) · both interpolate linearly

**Persian subtitles**

- `067.4–073.4` یک نمونهٔ تصادفی انتخاب می‌شود و BMU با argmin فاصلهٔ مربعی پیدا می‌شود.
- `073.6–079.6` پیشرفت برابر t تقسیم بر بیشینهٔ total منهای 1 و 1 است.
- `079.8–085.8` آلفا بین آلفای شروع و پایان با همین پیشرفت خطی تغییر می‌کند.
- `086.0–091.4` سیگما هم بین سیگمای شروع و پایان خطی کم می‌شود.
- `091.6–096.4` در آخرین به‌روزرسانی پیشرفت 1 است و به مقادیر پایانی می‌رسیم.

## Scene `gauss_h` (97–129 s)

**English slide text**

- Map distances and Gaussian weights
- map_dist² = Σ(node − node[j])² · h = exp(−map_dist² / 2σ²)

**Persian subtitles**

- `097.4–103.4` کد مختصات برنده را از همهٔ سطرهای node کم می‌کند و مربع می‌شود.
- `103.6–109.4` sum در محور یک، مجذور فاصلهٔ نقشهٔ هر خانه تا برنده را می‌سازد.
- `109.6–115.8` خط h با تابع نمایی، وزن گاوسی را برای همهٔ خانه‌ها یک‌جا حساب می‌کند.
- `116.0–122.0` برنده بیشترین وزن را دارد و با فاصلهٔ نقشه وزن نرم کم می‌شود.
- `122.2–128.6` هیچ ماسک سختی نیست؛ حتی خانه‌های دور وزن مثبت کوچک می‌گیرند.

## Scene `update` (129–155 s)

**English slide text**

- Vectorised update
- M += (alpha * h)[:, None] * (x - M) · every prototype moves

**Persian subtitles**

- `129.4–135.6` خط به‌روزرسانی از پخش برداری برای همهٔ پیش‌نمونه‌ها استفاده می‌کند.
- `135.8–141.8` آلفا ضربدر h یک مقدار برای هر پیش‌نمونه است و در اختلاف x منهای M ضرب می‌شود.
- `142.0–147.8` پس همهٔ خانه‌ها حرکت می‌کنند، ولی هر کدام به نسبت وزن گاوسی خودش.
- `148.0–154.4` آلفا اندازهٔ گام کلی و سیگما پهنای همسایگی را کنترل می‌کند.

## Scene `loop_snapshots` (155–179 s)

**English slide text**

- Snapshots and mesh drawing
- Initial · after epoch 18 · final · actual verified run

**Persian subtitles**

- `155.4–161.4` شمارندهٔ t بعد از هر مشاهده زیاد می‌شود و حلقه ادامه می‌یابد.
- `161.6–167.6` در پایان هر دوره، کد یک کپی از M را در snapshots ذخیره می‌کند.
- `167.8–173.0` نمودار لبه‌های مش را فقط بین همسایه‌های سطری و ستونی می‌کشد.
- `173.2–178.4` سه تصویر مش اولیه، میانی و نهایی اجرای تأییدشده را نشان می‌دهند.

## Scene `wrap` (179–191 s)

**English slide text**

- Gaussian ↔ hard radius
- Same BMU and loops · smooth exponential weights instead of a mask

**Persian subtitles**

- `179.4–184.8` نسخهٔ گاوسی فقط در بخش همسایگی با نسخهٔ شعاعی تفاوت دارد.
- `185.0–190.4` BMU، حلقه‌ها، برنامه‌های کاهش و snapshots همان الگوی قبلی را دارند.

