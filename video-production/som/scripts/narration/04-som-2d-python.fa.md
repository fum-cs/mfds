# Persian narration script — Video 4: Python Implementation of the Two-Dimensional SOM

- **Video:** 4
- **Title:** Python Implementation of the Two-Dimensional SOM
- **Language:** Persian
- **Total duration:** 3:11 (191 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — Python Implementation of the Two-Dimensional SOM

**Approx. time:** 0:00–0:07 (0–7 s, 7 s)

حالا کد پایتون مش گاوسی را می‌خوانیم. ساختار نزدیک به تابع شعاعی سخت است، ولی بخش همسایگی متفاوت است؛ پس هر خطی را که تغییر می‌کند با دقت می‌بینیم.

## Scene 2 — `setup` — Data and initial mesh

**Approx. time:** 0:07–0:37 (7–37 s, 30 s)

خط داده دویست و بیست نقطهٔ یکنواخت در مربع واحد می‌سازد. نقشه با یک list comprehension روی شاخص سطر i و ستون j ساخته می‌شود و بیست و پنج مختصات ثابت شبکه می‌دهد. وزن‌های اولیه از پنج مقدار با فاصلهٔ مساوی بین 0.4 و 0.6 در شبکه تکرار می‌شوند. در این لحظه مش هیچ اطلاعی از داده ندارد.

## Scene 3 — `gaussian_func` — The som_gaussian function

**Approx. time:** 0:37–1:07 (37–67 s, 30 s)

تابع ورودی‌های X، M، node، تعداد دوره‌ها، آلفای شروع و پایان، سیگمای شروع و پایان و snapshots را می‌گیرد. یک کپی از M می‌سازد و total را تعداد دوره‌ها ضربدر تعداد مشاهده‌ها حساب می‌کند: سی و پنج ضربدر دویست و بیست، یعنی هفت هزار و هفتصد. مقادیر پیش‌فرض همان مقادیر مثال مش گاوسی‌اند.

## Scene 4 — `bmu_sched` — BMU and the α, σ schedules

**Approx. time:** 1:07–1:37 (67–97 s, 30 s)

داخل حلقه‌ها یک نمونهٔ تصادفی انتخاب می‌شود و BMU با همان argmin فاصلهٔ مربعی قبلی پیدا می‌شود. سپس پیشرفت برابر t تقسیم بر بیشینهٔ total منهای 1 و 1 است. آلفا و سیگما هر دو با همین پیشرفت بین مقدار شروع و پایان خطی می‌شوند. در آخرین به‌روزرسانی پیشرفت 1 است، پس آلفا و سیگما به مقادیر پایانی می‌رسند.

## Scene 5 — `gauss_h` — Map distances and Gaussian weights

**Approx. time:** 1:37–2:09 (97–129 s, 32 s)

حالا بخش نقشه. کد مختصات نقشهٔ برنده را از همهٔ سطرهای node کم می‌کند، مربع می‌کند و در دو مختصات نقشه جمع می‌زند. این مجذور فاصلهٔ نقشه تا BMU است. خط h برابر نمایی منفی map_dist2 تقسیم بر دو سیگما مربع، وزن گاوسی را برای همهٔ خانه‌ها یک‌جا حساب می‌کند. برنده وزن یک و خانه‌های دور وزن‌های مثبت کوچک‌تر می‌گیرند.

## Scene 6 — `update` — Vectorised update

**Approx. time:** 2:09–2:35 (129–155 s, 26 s)

خط به‌روزرسانی از پخش برداری استفاده می‌کند. آلفا ضربدر h یک بردار ستونی با یک مقدار برای هر پیش‌نمونه است. آن را در اختلاف x منهای M هر سطر ضرب می‌کند و نتیجه را به M اضافه می‌کند. برخلاف تابع شعاعی سخت، ماسک منطقی وجود ندارد: همهٔ پیش‌نمونه‌ها حرکت می‌کنند، ولی هر کدام به نسبت وزن گاوسی خودش. آلفا اندازهٔ گام کلی و سیگما پهنای همسایگی را کنترل می‌کند.

## Scene 7 — `loop_snapshots` — Snapshots and mesh drawing

**Approx. time:** 2:35–2:59 (155–179 s, 24 s)

شمارندهٔ t بعد از هر مشاهده زیاد می‌شود و در پایان هر دوره کد یک کپی از M را در snapshots ذخیره می‌کند. نمودار لبه‌های مش را بین همسایه‌های سطری و ستونی می‌کشد، نه اتصال‌های قطری. سه تصویر مش اولیه، وضعیت بعد از دورهٔ هیجدهم و مش نهایی اجرای تأییدشده را نشان می‌دهند.

## Scene 8 — `wrap` — Gaussian ↔ hard radius

**Approx. time:** 2:59–3:11 (179–191 s, 12 s)

پس نسخهٔ گاوسی دقیقاً در یک بخش با نسخهٔ شعاعی تفاوت دارد: فاصلهٔ نقشه به وزن‌های نمایی نرم تبدیل می‌شود. BMU، ساختار حلقه، برنامه‌های کاهش و ذخیرهٔ snapshots همان الگوی قبلی را دارند.

