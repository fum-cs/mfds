# Python Implementation of the V-Shaped SOM (02-som-python-v-example)

## Scene `title` (0–7 s)

**English slide text**

- Python Implementation of the V-Shaped SOM
- From the SOM update rule to the course som() function

**Persian subtitles**

- `000.5–003.6` در این ویدیو کد پایتون SOM را با دادهٔ V‌شکل درس خط‌به‌خط بررسی می‌کنیم.
- `003.8–006.8` هر خط کد را به معادلهٔ ریاضی همان عملیات وصل می‌کنیم.

## Scene `setup` (7–39 s)

**English slide text**

- Data generation
- Seed 2 · upright V · horizontal initial chain

**Persian subtitles**

- `007.4–013.0` داده با مولد تصادفی و بذر دو تولید می‌شود؛ پس اجرای کد تکرارپذیر است.
- `013.2–018.6` u ارتفاع روی بازو است و side بازوی چپ یا راست را مشخص می‌کند.
- `018.8–024.0` X-v از کنار هم گذاشتن side ضربدر u و u، به‌اضافهٔ نویز، ساخته می‌شود.
- `024.2–030.0` بیست گره نقشه روی یک زنجیره و بیست وزن اولیه به‌صورت افقی تعریف می‌شوند.
- `030.2–038.4` در آموزش از بذر سه استفاده می‌شود؛ این همان تنظیم دفترچهٔ درس است.

## Scene `initial` (39–65 s)

**English slide text**

- Map coordinates and weights
- node_v is fixed · M0_v moves during training

**Persian subtitles**

- `039.4–045.0` node-v مختصات ثابت نقشه را نگه می‌دارد و در طول آموزش تغییر نمی‌کند.
- `045.2–051.0` M-صفر-v بردارهای پیش‌نمونهٔ اولیه در فضای ویژگی است.
- `051.2–057.0` در نمودار، نقطه‌های سبز داده و نقطه‌های نارنجی زنجیرهٔ افقی اولیه‌اند.
- `057.2–064.4` تابع آموزش روی کپی M کار می‌کند تا آرایهٔ اصلی دست‌نخورده بماند.

## Scene `function` (65–93 s)

**English slide text**

- Function header and training loops
- total = epochs × len(X) = 40 × 150 = 6000 updates

**Persian subtitles**

- `065.4–071.4` تابع som وزن‌ها، تعداد دوره‌ها، شعاع اولیه، بذر، مختصات نقشه و snapshots را می‌گیرد.
- `071.6–077.4` خط M.copy باعث می‌شود وزن‌های اصلی دست‌نخورده بمانند.
- `077.6–083.4` total برابر تعداد دوره‌ها ضربدر تعداد نمونه‌هاست: چهل ضربدر صد و پنجاه، یعنی شش هزار.
- `083.6–092.4` دو حلقهٔ تو‌در‌تو داریم: حلقهٔ بیرونی برای دوره‌ها و حلقهٔ درونی برای نمونه‌ها.

## Scene `bmu` (93–119 s)

**English slide text**

- Pick a sample, find the BMU
- distance² = (M − x)² summed over features · argmin selects the winner

**Persian subtitles**

- `093.4–099.0` در هر تکرار یک نمونهٔ تصادفی x از داده‌ها انتخاب می‌شود.
- `099.2–105.4` عبارت M منهای x مربع، اختلاف مربعی هر پیش‌نمونه تا x را می‌سازد.
- `105.6–111.4` sum در محور یک، فاصلهٔ مربعی هر گره را به یک عدد تبدیل می‌کند.
- `111.6–118.4` argmin شاخص j را برمی‌گرداند؛ همان j ستاره یا واحد برنده در فضای ویژگی.

## Scene `schedules_mask` (119–153 s)

**English slide text**

- Schedules and the neighbourhood mask
- ε and r decrease linearly · mask = map distance squared ≤ r squared

**Persian subtitles**

- `119.4–125.0` اپسیلون برابر یک منهای t تقسیم بر total است و خطی از یک به صفر می‌رسد.
- `125.2–131.4` شعاع از R-صفر شروع می‌شود و مخرج آن total منهای یک است تا در پایان صفر شود.
- `131.6–138.0` خط همسایگی، فاصلهٔ مربعی هر گره روی نقشه تا برنده را حساب می‌کند.
- `138.2–144.2` گره‌هایی که فاصله‌شان کمتر یا مساوی r است True می‌شوند و به‌روزرسانی می‌شوند.
- `144.4–152.4` چون r خطی کم می‌شود، در پایان فقط گره‌های بسیار نزدیک به برنده شریک می‌مانند.

## Scene `update` (153–181 s)

**English slide text**

- Updating the selected weights
- M[neighbours] += eps * (x - M[neighbours]) · then t += 1

**Persian subtitles**

- `153.4–159.4` خط به‌روزرسانی فقط سطرهایی را تغییر می‌دهد که همسایگی‌شان True شده است.
- `159.6–165.6` اپسیلون ضربدر x منهای وزن قبلی، همان رابطهٔ w به‌علاوهٔ اپسیلون ضربدر x منهای w است.
- `165.8–172.0` گره‌های بیرون ماسک وزن خود را نگه می‌دارند و حرکت نمی‌کنند.
- `172.2–180.6` سپس t یک واحد زیاد می‌شود و نمونهٔ تصادفی بعدی وارد حلقه می‌شود.

## Scene `train_result` (181–205 s)

**English slide text**

- Snapshots and the trained chain
- Initial · after epoch 20 · final · actual verified run

**Persian subtitles**

- `181.4–187.4` در پایان هر دوره می‌توان یک کپی از وزن‌ها را در snapshots ذخیره کرد.
- `187.6–193.6` زنجیره با حفظ ترتیب گره‌ها به شکل V خم شده است.
- `193.8–199.4` نتیجهٔ خام هنوز یک بخش کوتاه تاخورده نزدیک رأس دارد.
- `199.6–204.4` این خروجی واقعی الگوریتم است و دستی تغییر داده نشده است.

## Scene `wrap` (205–215 s)

**English slide text**

- Equation ↔ code
- BMU → argmin · neighbourhood → node distance mask · update → M[neighbours]

**Persian subtitles**

- `205.4–210.4` هر نماد معادلهٔ SOM یک خط مشخص در کد پایتون دارد.
- `210.6–214.6` انتخاب برنده، همسایگی و به‌روزرسانی همین سه بخش کد هستند.

