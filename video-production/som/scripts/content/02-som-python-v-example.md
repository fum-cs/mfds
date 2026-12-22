# Python Implementation of the V-Shaped SOM (02-som-python-v-example)

## Scene `title` (0–7 s)

**English slide text**

- Python Implementation of the V-Shaped SOM
- From the SOM update rule to the som() function

**Persian subtitles**

- `000.5–003.6` در این ویدیو کد پایتون SOM را با دادهٔ V‌شکل خط‌به‌خط بررسی می‌کنیم.
- `003.8–006.8` هر خط کد را به معادلهٔ ریاضی همان عملیات وصل می‌کنیم.

## Scene `setup` (7–39 s)

**English slide text**

- Data generation
- 150 observations · upright V · horizontal initial chain at x₂ = 0.5

**Persian subtitles**

- `007.4–013.0` صد و پنجاه مشاهده در اطراف یک V قائم تولید می‌کنیم.
- `013.2–018.6` u ارتفاع روی بازو است و side بازوی چپ یا راست را مشخص می‌کند.
- `018.8–024.0` Xv از کنار هم گذاشتن side ضربدر u و u، به‌اضافهٔ نویز، ساخته می‌شود.
- `024.2–030.0` n_nodes تعداد گره‌ها را 11 قرار می‌دهد؛ node_v ثابت و M0_v پیش‌نمونهٔ اولیه است.
- `030.2–038.4` M0_v یک زنجیرهٔ افقی در ارتفاع 0.5 در فضای ویژگی است.

## Scene `initial` (39–65 s)

**English slide text**

- The objects in the code: Xv, M0_v, node_v
- Two roles in one feature space · node_v is fixed 1-D map topology

**Persian subtitles**

- `039.4–045.0` Xv مشاهده‌ها و M0_v پیش‌نمونه‌های اولیه‌اند؛ هر دو در یک فضای ویژگی دوبعدی.
- `045.2–051.0` node_v مختصات ثابت نقشهٔ یک‌بعدی است و در طول آموزش تغییر نمی‌کند.
- `051.2–057.0` node_v ترتیب و همسایگی زنجیره را تعیین می‌کند؛ M0_v در آموزش به‌روز می‌شود.
- `057.2–064.4` پس node_v و M0_v دو نقش متفاوت دارند، نه دو فضای متفاوت.

## Scene `function` (65–93 s)

**English slide text**

- Function header and training loops
- total = epochs × len(X) = 40 × 150 = 6000 updates

**Persian subtitles**

- `065.4–071.4` تابع som وزن‌ها، دوره‌ها، شعاع اولیه، node_v و snapshots را می‌گیرد.
- `071.6–077.4` کپی گرفتن از M باعث می‌شود وزن‌های اصلی دست‌نخورده بمانند.
- `077.6–083.4` total برابر تعداد دوره‌ها ضربدر تعداد نمونه‌هاست: 40 ضربدر 150، یعنی 6000.
- `083.6–092.4` دو حلقهٔ تو‌در‌تو داریم: حلقهٔ بیرونی برای دوره‌ها و حلقهٔ درونی برای نمونه‌ها.

## Scene `bmu` (93–119 s)

**English slide text**

- Pick a sample, find the BMU
- distance² = (M − x)² summed over features · argmin selects the winner

**Persian subtitles**

- `093.4–099.0` در هر تکرار یک نمونهٔ تصادفی x از داده‌ها انتخاب می‌شود.
- `099.2–105.4` عبارت محاسبهٔ فاصله، اختلاف M و x را مربع می‌کند.
- `105.6–111.4` sum در محور یک، فاصلهٔ مربعی هر گره را به یک عدد تبدیل می‌کند.
- `111.6–118.4` argmin شاخص j را برمی‌گرداند؛ همان واحد برنده در فضای ویژگی.

## Scene `schedules_mask` (119–153 s)

**English slide text**

- Schedules and the neighbourhood mask
- eps and r decrease linearly · mask = map distance squared ≤ r squared

**Persian subtitles**

- `119.4–125.0` مقدار eps برابر 1 منهای t تقسیم بر total است و خطی از 1 به 0 می‌رسد.
- `125.2–131.4` شعاع r از R0 شروع می‌شود و مخرج total منهای 1 است تا در پایان صفر شود.
- `131.6–138.0` خط همسایگی، مجذور فاصلهٔ نقشه‌ای هر گره تا برنده را حساب می‌کند.
- `138.2–144.2` گره‌هایی که فاصله‌شان کمتر یا مساوی r است True می‌شوند و به‌روزرسانی می‌شوند.
- `144.4–152.4` چون r خطی کم می‌شود، در پایان فقط گره‌های بسیار نزدیک به برنده شریک می‌مانند.

## Scene `update` (153–181 s)

**English slide text**

- Updating the selected weights
- M[neighbours] += eps * (x - M[neighbours]) · then t += 1

**Persian subtitles**

- `153.4–159.4` خط به‌روزرسانی فقط سطرهایی را تغییر می‌دهد که همسایگی‌شان True شده است.
- `159.6–165.6` eps ضربدر اختلاف x و وزن قبلی، همان رابطهٔ به‌روزرسانی روی تصویر است.
- `165.8–172.0` گره‌های بیرون ماسک وزن خود را نگه می‌دارند و حرکت نمی‌کنند.
- `172.2–180.6` سپس t یک واحد زیاد می‌شود و نمونهٔ تصادفی بعدی وارد حلقه می‌شود.

## Scene `train_result` (181–205 s)

**English slide text**

- Snapshots and the trained chain
- Initial · after epoch 20 · final · actual verified run

**Persian subtitles**

- `181.4–187.4` در پایان هر دوره می‌توان یک کپی از وزن‌ها را در snapshots ذخیره کرد.
- `187.6–193.6` زنجیره با حفظ ترتیب گره‌ها به شکل V خم شده است.
- `193.8–199.4` در این اجرا زنجیره تمیز روی دو بازو می‌نشیند و پیچ اضافی ندارد.
- `199.6–204.4` این خروجی واقعی الگوریتم است و دستی تغییر داده نشده است.

## Scene `wrap` (205–215 s)

**English slide text**

- Equation ↔ code
- BMU → argmin · neighbourhood → node distance mask · update → M[neighbours]

**Persian subtitles**

- `205.4–210.4` هر نماد معادلهٔ SOM یک خط مشخص در کد پایتون دارد.
- `210.6–214.6` انتخاب برنده، همسایگی و به‌روزرسانی همین سه بخش کد هستند.

