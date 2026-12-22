VIDEO = {
    "key": "video4",
    "comp": "SomPythonMesh",
    "filename": "04-som-python-2d-example",
    "title_en": "Python Implementation of the Two-Dimensional SOM",
    "title_fa": "پیاده‌سازی پایتون SOM دوبعدی",
    "thumb_time": 180,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb",
    "tags": ["SOM Python", "Gaussian neighbourhood code", "som_gaussian", "NumPy",
             "map distance", "sigma schedule", "alpha schedule", "MFDS",
             "پیاده‌سازی پایتون", "همسایگی گاوسی", "کد نومپی"],
    "objectives": [
        "Read the grid and initial-mesh code for the 5×5 SOM.",
        "Connect the Gaussian weight equation to the exp and map_dist2 lines.",
        "Explain the α(t) and σ(t) schedules with the exact progress formula.",
        "Explain how the vectorised update changes every prototype.",
        "Connect snapshots and the training loop to the observed mesh.",
    ],
    "description_en": (
        "A silent instructional video (English on-screen content, Persian subtitles) that explains the Python "
        "implementation of the two-dimensional SOM with a Gaussian neighbourhood from the MFDS notebook. It covers "
        "the 5×5 grid and initial mesh, the som_gaussian function, BMU selection, α and σ schedules, map-distance "
        "weights, and the vectorised NumPy update, using the actual seed-7 data and seed-0 training run.\n\n"
        "Course page: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "Notebook: https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb\n"
        "Source and licence: MFDS course materials, Computer Science Department, Ferdowsi University of Mashhad "
        "(CC0 per repository notice)."
    ),
    "description_fa": (
        "ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که پیاده‌سازی پایتون SOM دوبعدی با همسایگی "
        "گاوسی را از دفترچهٔ MFDS توضیح می‌دهد: شبکهٔ ۵ در ۵ و مش اولیه، تابع som_gaussian، انتخاب BMU، برنامهٔ آلفا "
        "و سیگما، وزن‌های فاصلهٔ نقشه و به‌روزرسانی برداری در NumPy، با دادهٔ واقعی بذر ۷ و آموزش بذر صفر.\n\n"
        "صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "مخزن درس: https://github.com/fum-cs/mfds\n"
        "منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد (CC0 طبق اعلام مخزن)."
    ),
    "attribution": (
        "Course material: MFDS, Department of Computer Science, Ferdowsi University of Mashhad; instructor "
        "Mahmood Amintoosi. Code shown matches notebook cells som-mesh-code and som-mesh-explain. Repository "
        "notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "Now we read the Python code for the Gaussian mesh. The structure is close to the hard-radius function, but the neighbourhood part is different, so we will look carefully at every line that changes."),
        ("setup", "The data line creates two hundred twenty uniform points in the unit square with seed seven. The map is built by a list comprehension over row index i and column index j, giving twenty-five fixed grid coordinates. The initial weights use five evenly spaced values from zero point two to zero point eight, repeated over the grid. The mesh has no knowledge of the data at this point."),
        ("gaussian_func", "The function accepts X, M, node, the number of epochs, alpha-zero and alpha-one, sigma-zero and sigma-one, a seed, and snapshots. It copies M and computes total equals epochs times the number of observations, here thirty-five times two hundred twenty, which is seven thousand seven hundred. The defaults are the values used in the notebook."),
        ("bmu_sched", "Inside the loops, a random sample is drawn and the BMU is found with the same squared-distance argmin as before. Then progress is t divided by max of total minus one and one. Alpha and sigma both interpolate linearly from their start to their end values using progress. At the last update, progress is one, so alpha equals alpha-one and sigma equals sigma-one."),
        ("gauss_h", "Now the map part. The code subtracts the winner's map coordinate from every row of node, squares it, and sums across the two map coordinates. That is the squared map distance to the BMU. The line h equals exp of minus map-distance-squared over two sigma squared evaluates the Gaussian neighbourhood for every cell at once. The winner gets h equals one, and distant cells get progressively smaller positive weights."),
        ("update", "The update line uses broadcasting. Alpha times h is a column vector with one value per prototype. It multiplies the difference x minus M for each row and adds the result to M. Unlike the hard-radius function, there is no Boolean mask: every prototype moves, but each one moves in proportion to its Gaussian weight. The learning rate alpha controls the overall step size, and sigma controls how wide the neighbourhood is."),
        ("loop_snapshots", "The update counter increments after each observation, and at the end of each epoch the code saves a copy of M when snapshots are requested. The plot uses the mesh edges between row and column neighbours, not diagonal connections. The three panels show the initial mesh, the state after epoch eighteen, and the final trained mesh from the verified run."),
        ("wrap", "So the Gaussian version differs from the hard-radius version in exactly one block: map distances become smooth exponential weights. The BMU, the loop structure, the schedules, and the snapshot mechanism follow the same pattern."),
    ],
    "narration_fa": [
        ("title", "حالا کد پایتون مش گاوسی را می‌خوانیم. ساختار نزدیک به تابع شعاعی سخت است، ولی بخش همسایگی متفاوت است؛ پس هر خطی را که تغییر می‌کند با دقت می‌بینیم."),
        ("setup", "خط داده دویست و بیست نقطهٔ یکنواخت در مربع واحد با بذر هفت می‌سازد. نقشه با یک comprehendsion روی شاخص سطر i و ستون j ساخته می‌شود و بیست و پنج مختصات ثابت شبکه می‌دهد. وزن‌های اولیه از پنج مقدار با فاصلهٔ مساوی بین صفر و دو دهم تا صفر و هشت دهم در شبکه تکرار می‌شوند. در این لحظه مش هیچ اطلاعی از داده ندارد."),
        ("gaussian_func", "تابع ورودی‌های X، M، node، تعداد دوره‌ها، آلفای شروع و پایان، سیگمای شروع و پایان، بذر و snapshots را می‌گیرد. یک کپی از M می‌سازد و total را تعداد دوره‌ها ضربدر تعداد مشاهده‌ها حساب می‌کند: سی و پنج ضربدر دویست و بیست، یعنی هفت هزار و هفتصد. مقادیر پیش‌فرض همان مقادیر دفترچه‌اند."),
        ("bmu_sched", "داخل حلقه‌ها یک نمونهٔ تصادفی انتخاب می‌شود و BMU با همان argmin فاصلهٔ مربعی قبلی پیدا می‌شود. سپس پیشرفت برابر t تقسیم بر بیشینهٔ total منهای یک و یک است. آلفا و سیگما هر دو با همین پیشرفت بین مقدار شروع و پایان خطی می‌شوند. در آخرین به‌روزرسانی پیشرفت یک است، پس آلفا و سیگما به مقادیر پایانی می‌رسند."),
        ("gauss_h", "حالا بخش نقشه. کد مختصات نقشهٔ برنده را از همهٔ سطرهای node کم می‌کند، مربع می‌کند و در دو مختصات نقشه جمع می‌زند. این مربع فاصلهٔ نقشه تا BMU است. خط h برابر نمایی منفی فاصلهٔ مربع تقسیم بر دو سیگما مربع، وزن گاوسی را برای همهٔ خانه‌ها یک‌جا حساب می‌کند. برنده وزن یک و خانه‌های دور وزن‌های مثبت کوچک‌تر می‌گیرند."),
        ("update", "خط به‌روزرسانی از پخش برداری استفاده می‌کند. آلفا ضربدر h یک بردار ستونی با یک مقدار برای هر پیش‌نمونه است. آن را در اختلاف x منهای M هر سطر ضرب می‌کند و نتیجه را به M اضافه می‌کند. برخلاف تابع شعاعی سخت، ماسک منطقی وجود ندارد: همهٔ پیش‌نمونه‌ها حرکت می‌کنند، ولی هر کدام به نسبت وزن گاوسی خودش. آلفا اندازهٔ گام کلی و سیگما پهنای همسایگی را کنترل می‌کند."),
        ("loop_snapshots", "شمارندهٔ به‌روزرسانی بعد از هر مشاهده زیاد می‌شود و در پایان هر دوره کد یک کپی از M را در snapshots ذخیره می‌کند. نمودار لبه‌های مش را بین همسایه‌های سطری و ستونی می‌کشد، نه اتصال‌های قطری. سه تصویر مش اولیه، وضعیت بعد از دورهٔ هیجدهم و مش نهایی اجرای تأییدشده را نشان می‌دهند."),
        ("wrap", "پس نسخهٔ گاوسی دقیقاً در یک بخش با نسخهٔ شعاعی تفاوت دارد: فاصلهٔ نقشه به وزن‌های نمایی نرم تبدیل می‌شود. BMU، ساختار حلقه، برنامه‌های کاهش و ذخیرهٔ snapshots همان الگوی قبلی را دارند."),
    ],
    "scenes": [
        {
            "id": "title", "start": 0, "end": 7,
            "slide": ["Python Implementation of the Two-Dimensional SOM", "From the Gaussian neighbourhood equation to som_gaussian()"],
            "cues": [
                (0.5, 3.6, "در این ویدیو کد پایتون SOM دوبعدی با همسایگی گاوسی را خط‌به‌خط می‌خوانیم."),
                (3.8, 6.8, "ساختار شبیه نسخهٔ شعاعی است، ولی بخش همسایگی متفاوت است."),
            ],
        },
        {
            "id": "setup", "start": 7, "end": 37,
            "slide": ["Data and initial mesh", "220 points · seed 7 · 5×5 map · initial mesh 0.2 to 0.8"],
            "cues": [
                (7.4, 13.2, "داده دویست و بیست نقطهٔ یکنواخت در مربع واحد با بذر هفت است."),
                (13.4, 19.4, "node-mesh با دو حلقه روی شاخص سطر و ستون بیست و پنج مختصات ثابت می‌سازد."),
                (19.6, 25.6, "پیش‌نمونه‌های اولیه از پنج مقدار مساوی بین صفر و دو دهم تا صفر و هشت دهم ساخته می‌شوند."),
                (25.8, 31.6, "در ابتدا مش منظم است و هیچ اطلاعی از ابر داده ندارد."),
                (31.8, 36.4, "این دو آرایه را نباید یکی گرفت: node مختصات نقشه و M وزن‌هاست."),
            ],
        },
        {
            "id": "gaussian_func", "start": 37, "end": 67,
            "slide": ["The som_gaussian function", "Defaults: epochs 35 · α 0.35→0.04 · σ 2.5→0.35 · total 7700"],
            "cues": [
                (37.4, 43.4, "تابع وزن‌ها، مختصات نقشه، دوره‌ها، آلفا و سیگما، بذر و snapshots را می‌گیرد."),
                (43.6, 49.4, "M.copy باعث می‌شود آرایهٔ اولیه دست‌نخورده بماند."),
                (49.6, 55.4, "total برابر سی و پنج ضربدر دویست و بیست، یعنی هفت هزار و هفتصد به‌روزرسانی است."),
                (55.6, 61.6, "دو حلقهٔ تو‌در‌تو دوره‌ها و نمونه‌های هر دوره را طی می‌کنند."),
                (61.8, 66.4, "همهٔ مقادیر پیش‌فرض همان مقادیر مثال مش در دفترچه‌اند."),
            ],
        },
        {
            "id": "bmu_sched", "start": 67, "end": 97,
            "slide": ["BMU and the α, σ schedules", "progress = t / (total − 1) · both interpolate linearly"],
            "cues": [
                (67.4, 73.4, "یک نمونهٔ تصادفی انتخاب می‌شود و BMU با argmin فاصلهٔ مربعی پیدا می‌شود."),
                (73.6, 79.6, "پیشرفت برابر t تقسیم بر بیشینهٔ total منهای یک و یک است."),
                (79.8, 85.8, "آلفا بین آلفای شروع و پایان با همین پیشرفت خطی تغییر می‌کند."),
                (86.0, 91.4, "سیگما هم بین سیگمای شروع و پایان خطی کم می‌شود."),
                (91.6, 96.4, "در آخرین به‌روزرسانی پیشرفت یک است و به مقادیر پایانی می‌رسیم."),
            ],
        },
        {
            "id": "gauss_h", "start": 97, "end": 129,
            "slide": ["Map distances and Gaussian weights", "map_dist² = Σ(node − node[j])² · h = exp(−map_dist² / 2σ²)"],
            "cues": [
                (97.4, 103.4, "کد مختصات برنده را از همهٔ سطرهای node کم می‌کند و مربع می‌شود."),
                (103.6, 109.4, "sum در محور یک، مربع فاصلهٔ نقشهٔ هر خانه تا برنده را می‌سازد."),
                (109.6, 115.8, "خط h با تابع نمایی، وزن گاوسی را برای همهٔ خانه‌ها یک‌جا حساب می‌کند."),
                (116.0, 122.0, "برنده بیشترین وزن را دارد و با فاصلهٔ نقشه وزن نرم کم می‌شود."),
                (122.2, 128.6, "هیچ ماسک سختی نیست؛ حتی خانه‌های دور وزن مثبت کوچک می‌گیرند."),
            ],
        },
        {
            "id": "update", "start": 129, "end": 155,
            "slide": ["Vectorised update", "M += (alpha * h)[:, None] * (x - M) · every prototype moves"],
            "cues": [
                (129.4, 135.6, "خط به‌روزرسانی از پخش برداری برای همهٔ پیش‌نمونه‌ها استفاده می‌کند."),
                (135.8, 141.8, "آلفا ضربدر h یک مقدار برای هر پیش‌نمونه است و در اختلاف x منهای M ضرب می‌شود."),
                (142.0, 147.8, "پس همهٔ خانه‌ها حرکت می‌کنند، ولی هر کدام به نسبت وزن گاوسی خودش."),
                (148.0, 154.4, "آلفا اندازهٔ گام کلی و سیگما پهنای همسایگی را کنترل می‌کند."),
            ],
        },
        {
            "id": "loop_snapshots", "start": 155, "end": 179,
            "slide": ["Snapshots and mesh drawing", "Initial · after epoch 18 · final · actual verified run"],
            "cues": [
                (155.4, 161.4, "شمارندهٔ t بعد از هر مشاهده زیاد می‌شود و حلقه ادامه می‌یابد."),
                (161.6, 167.6, "در پایان هر دوره، کد یک کپی از M را در snapshots ذخیره می‌کند."),
                (167.8, 173.0, "نمودار لبه‌های مش را فقط بین همسایه‌های سطری و ستونی می‌کشد."),
                (173.2, 178.4, "سه تصویر مش اولیه، میانی و نهایی اجرای تأییدشده را نشان می‌دهند."),
            ],
        },
        {
            "id": "wrap", "start": 179, "end": 191,
            "slide": ["Gaussian ↔ hard radius", "Same BMU and loops · smooth exponential weights instead of a mask"],
            "cues": [
                (179.4, 184.8, "نسخهٔ گاوسی فقط در بخش همسایگی با نسخهٔ شعاعی تفاوت دارد."),
                (185.0, 190.4, "BMU، حلقه‌ها، برنامه‌های کاهش و snapshots همان الگوی قبلی را دارند."),
            ],
        },
    ],
}
