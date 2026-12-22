# Understanding the Python Implementation (04-som-python-implementation)

## Scene `title` (0–7 s)

**English slide text**

- Understanding the Python Implementation
- From the SOM update rule to the som() function

**Persian subtitles**

- `000.6–004.6` در این ویدیو کد پایتون SOM را از درس بررسی می‌کنیم و هر خط را به عملیات ریاضی آن وصل می‌کنیم.
- `004.8–006.8` کد همان تابع som است که در دو مثال قبلی اجرا شد.

## Scene `setup` (7–34 s)

**English slide text**

- Setup: data and map coordinates
- Xv (150×2) · node_v (20×2) map coordinates · M0_v (20×2) weights

**Persian subtitles**

- `007.4–013.6` ابتدا دادهٔ Vشکل و نقشهٔ یک‌بعدی ساخته می‌شوند؛ تولید داده با seed=2 تکرارپذیر است.
- `013.8–020.0` ماتریس node_v مختصات ثابت شبکه را نگه می‌دارد؛ اینجا یک زنجیرهٔ یک‌بعدی از ۲۰ گره.
- `020.2–026.2` M0_v بردارهای وزن اولیه در فضای ویژگی است؛ یک خط عمودی مستقیم.
- `026.4–033.0` node_v فضای نقشه را تعریف می‌کند و M0_v فضای ویژگی را؛ این دو را نباید یکی گرفت.

## Scene `loops` (34–60 s)

**English slide text**

- Function header and loops
- total = epochs × len(X) · outer loop epochs · inner loop samples

**Persian subtitles**

- `034.4–041.0` تابع som وزن‌های اولیه، تعداد دوره‌ها، شعاع اولیه، seed و مختصات نقشه را می‌گیرد.
- `041.2–046.4` خط M.copy() باعث می‌شود وزن‌های اصلی دست‌نخورده بمانند.
- `046.6–052.4` total تعداد کل به‌روزرسانی‌هاست: تعداد دوره‌ها ضربدر تعداد نمونه‌ها.
- `052.6–059.4` دو حلقهٔ تودرتو داریم: حلقهٔ بیرونی برای دوره‌ها و حلقهٔ درونی برای نمونه‌های هر دوره.

## Scene `bmu` (60–94 s)

**English slide text**

- Pick a sample, find the BMU
- distance² = (M − x)² summed over features · argmin selects the winner

**Persian subtitles**

- `060.4–066.0` در هر تکرار، یک نمونه به‌صورت تصادفی از داده‌ها انتخاب می‌شود.
- `066.2–072.4` عبارت (M - x) ** 2 فاصلهٔ مربعی هر بردار وزن تا x را حساب می‌کند.
- `072.6–079.4` با sum(axis=1) مجموع مربع‌ها برای هر واحد به دست می‌آید و argmin کمترین را برمی‌گرداند.
- `079.6–086.0` پس j شمارهٔ واحد برنده یا همان BMU است؛ نزدیک‌ترین وزن به نمونه.
- `086.2–093.4` این همان رابطهٔ j* = argmin ||x - w_i|| در ویدیوی اول است.

## Scene `neighbours` (94–132 s)

**English slide text**

- Schedules and the neighbourhood mask
- α and r decrease linearly · neighbours have map distance ≤ r

**Persian subtitles**

- `094.4–100.6` نرخ یادگیری eps به‌صورت خطی از یک به صفر کاهش می‌یابد.
- `100.8–107.4` شعاع همسایگی r هم از R0 شروع می‌شود و تا رسیدن به پایان آموزش کم می‌شود.
- `107.6–114.0` خط neighbours فاصلهٔ مربعی هر گره روی نقشه را از برنده حساب می‌کند.
- `114.2–121.0` گره‌هایی که فاصله‌شان کمتر یا مساوی r است، True می‌شوند و در به‌روزرسانی شرکت می‌کنند.
- `121.2–129.4` پس هرچه از برنده دورتر باشیم، شانس شرکت در این گام کمتر است؛ با کوچک شدن r فقط همسایه‌های نزدیک می‌مانند.

## Scene `update` (132–162 s)

**English slide text**

- Updating the selected weights
- M[neighbours] += eps * (x - M[neighbours]) · then t += 1

**Persian subtitles**

- `132.4–138.6` خط به‌روزرسانی، بردار وزن گره‌های انتخاب‌شده را به سمت x حرکت می‌دهد.
- `138.8–145.4` این همان رابطهٔ w + α(x − w) است که در ویدیوی اول دیدیم.
- `145.6–152.0` گره‌های بیرون از شعاع دست‌نخورده می‌مانند و فقط همسایه‌های برنده تغییر می‌کنند.
- `152.2–158.0` سپس شمارندهٔ t یک واحد زیاد می‌شود و نوبت نمونهٔ بعدی است.

## Scene `loop_anim` (162–190 s)

**English slide text**

- Snapshots and the training loop
- Repeat updates until the map is organized · return M

**Persian subtitles**

- `162.4–168.4` در پایان هر دوره، اگر snapshots داده شده باشد، وضعیت وزن‌ها ذخیره می‌شود.
- `168.6–174.4` حلقه آن‌قدر تکرار می‌شود تا شبکه با شکل داده سازمان یابد.
- `174.6–181.0` خروجی نهایی M همان بردارهای وزن آموزش‌دیده است.
- `181.2–189.4` همان‌طور که می‌بینید، کد زنجیره را از یک خط مستقیم به یک منحنی Vشکل تبدیل می‌کند که همسایگی گره‌ها را حفظ کرده.

## Scene `colour` (190–218 s)

**English slide text**

- The colour example and its visualization
- C = som(colours, C0, epochs=30, R0=6.0, node=node_c) · imshow(M.reshape(Q, Q, 3))

**Persian subtitles**

- `190.4–197.4` مثال رنگ هم دقیقاً با همین تابع اجرا می‌شود؛ فقط شبکه دوبعدی ۱۲ در ۱۲ و داده سه‌بعدی است.
- `197.6–204.6` دستور reshape، ۱۴۴ بردار وزن را به یک تصویر ۱۲ در ۱۲ در ۳ تبدیل می‌کند.
- `204.8–211.6` گزینهٔ interpolation با مقدار nearest باعث می‌شود رنگ هر خانه دقیقاً همان بردار RGB آن خانه باشد.
- `211.8–217.6` پس تصویر نهایی، خروجی واقعی مدل SOM است و هیچ تقریبی در آن نیست.

## Scene `wrap` (218–232 s)

**English slide text**

- Equation ↔ code
- BMU → argmin · neighbourhood → node distances · update → M[neighbours]

**Persian subtitles**

- `218.4–224.6` به این ترتیب، هر بخش معادلهٔ SOM یک خط مشخص در کد پایتون دارد.
- `224.8–231.4` انتخاب برنده با argmin، همسایگی با فاصلهٔ node و به‌روزرسانی با M[neighbours] انجام می‌شود.
