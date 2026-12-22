VIDEO = {
    "key": "video3",
    "comp": "SomMesh",
    "filename": "03-som-2d-gaussian-mesh",
    "narration_slug": "03-som-gaussian-mesh",
    "title_en": "Two-Dimensional SOM and the Gaussian Neighbourhood",
    "title_fa": "SOM دوبعدی و همسایگی گاوسی",
    "thumb_time": 206,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb",
    "tags": ["Self-Organizing Map", "2D SOM", "Gaussian neighbourhood", "neighbourhood function",
             "map space", "mesh", "alpha schedule", "sigma schedule", "MFDS",
             "نقشه خودسازمانده دوبعدی", "همسایگی گاوسی", "پهنای همسایگی"],
    "objectives": [
        "Explain how a 5×5 grid of prototypes adapts to a 2-D square cloud.",
        "Write the Gaussian neighbourhood function and interpret σ(t).",
        "Contrast hard-radius and Gaussian neighbourhood weights.",
        "Explain the linear schedules for α(t) and σ(t).",
        "Interpret mesh expansion from the centre and the role of map coordinates.",
    ],
    "description_en": (
        "A silent instructional video (English on-screen content, Persian subtitles) on a two-dimensional 5×5 "
        "Self-Organizing Map with a Gaussian neighbourhood function. It defines the Gaussian weights, compares them "
        "with a hard-radius neighbourhood, explains the α(t) and σ(t) schedules, and shows the mesh expanding from "
        "the central square 0.4 to 0.6 over 220 points in a unit square using the exact implementation.\n\n"
        "Course page: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "Notebook: https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb\n"
        "Source and licence: MFDS course materials, Computer Science Department, Ferdowsi University of Mashhad "
        "(CC0 per repository notice)."
    ),
    "description_fa": (
        "ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) دربارهٔ SOM دوبعدی با شبکهٔ ۵ در ۵ و "
        "همسایگی گاوسی. تابع وزن گاوسی تعریف می‌شود، با همسایگی شعاعی سخت مقایسه می‌شود، برنامهٔ کاهش آلفا و "
        "سیگما توضیح داده می‌شود و گسترش مش از مربع مرکزی 0.4 تا 0.6 روی ۲۲۰ نقطه در مربع واحد با کد دقیق "
        "نشان داده می‌شود.\n\n"
        "صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "مخزن درس: https://github.com/fum-cs/mfds\n"
        "منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد (CC0 طبق اعلام مخزن)."
    ),
    "attribution": (
        "Course material: MFDS, Department of Computer Science, Ferdowsi University of Mashhad; instructor "
        "Mahmood Amintoosi. Mesh experiment follows the course notebook Self-Organizing-Maps.ipynb. "
        "Repository notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "In the second example, the map itself is two-dimensional: a five by five grid of twenty-five prototypes. The observations are two hundred twenty points spread across a square. The key new idea is the neighbourhood function."),
        ("model2d", "Map space is now a five by five grid with fixed integer coordinates from zero to four in each direction. Every grid cell owns a prototype in the two-dimensional feature space. Initially the twenty-five prototypes form a regular mesh over the central part of the square, built from five evenly spaced values from zero point four to zero point six in each direction. Map neighbours are cells one grid step apart; those connections stay fixed forever."),
        ("gaussian", "Here the update uses a Gaussian neighbourhood. For a winner at map coordinate r-c and another cell at r-j, the weight is exp of minus the squared map distance divided by two sigma squared. At the winner the weight is one, and it decays smoothly with grid distance. There is no hard cutoff. Compare this with the hard-radius rule, where every cell inside the radius gets the same weight one and cells outside get zero. The Gaussian update multiplies the learning rate alpha and the weight h, so distant cells still move a little rather than all or nothing."),
        ("gauss_sched", "Two schedules control the process. Alpha starts at zero point thirty-five and ends at zero point zero four. Sigma starts at two point five cells and ends at zero point thirty-five. Both interpolate linearly with progress, which is t divided by total minus one. Early on, sigma is broad enough to coordinate distant grid cells; late in training, sigma is below one cell, so each observation mainly refines its local neighbourhood."),
        ("mesh_data", "Here is the actual dataset: two hundred twenty uniform points in the unit square. The map coordinates are a five by five row-major grid with twenty-five rows. The initial prototypes are built from a linspace of five values between zero point four and zero point six, repeated for the two coordinates. Training uses thirty-five epochs and seven thousand seven hundred online updates. Because the initial mesh covers only the small central square, the expansion over the full square is easy to see."),
        ("mesh_step", "Watch one real update. A point x is sampled. The BMU is the prototype closest to x in feature space. The right panel shows the Gaussian weights over the five by five grid for the current sigma: brightest at the winner, fading smoothly outward. Every cell moves toward x, scaled by alpha times its own weight. Unlike the hard-radius case, the whole grid receives a small update."),
        ("mesh_training", "During training, the mesh expands from the small central square toward the edges of the data cloud and bends to follow it. Grid lines remain connected in the same order, but their lengths and angles change. The schedules shrink the plasticity: broad movements happen first, and later steps make smaller local corrections."),
        ("mesh_result", "The three panels show the initial mesh, the state after epoch eighteen, and the final mesh. The result covers the square while keeping the grid connectivity. This is neighbourhood cooperation at work, not a guarantee of a distortion-free map: the mesh can still stretch and shear where the data pull it."),
    ],
    "narration_fa": [
        ("title", "در مثال دوم، خود نقشه دوبعدی است: یک شبکهٔ پنج در پنج با بیست و پنج پیش‌نمونه. داده‌ها دویست و بیست نقطه‌اند که در یک مربع پخش شده‌اند. ایدهٔ جدید اصلی، تابع همسایگی است."),
        ("model2d", "فضای نقشه حالا یک شبکهٔ پنج در پنج با مختصات صحیح ثابت صفر تا چهار در هر جهت است. هر خانه یک پیش‌نمونه در فضای ویژگی دوبعدی دارد. در ابتدا بیست و پنج پیش‌نمونه یک مش منظم در بخش مرکزی مربع می‌سازند که از پنج مقدار با فاصلهٔ مساوی بین 0.4 و 0.6 در هر دو مختصات ساخته شده است. همسایه‌های نقشه خانه‌هایی با فاصلهٔ یک گام شبکه‌اند و این اتصال‌ها همیشه ثابت می‌مانند."),
        ("gaussian", "اینجا به‌روزرسانی از همسایگی گاوسی استفاده می‌کند. برای برنده در مختصات نقشه r_c و خانهٔ دیگری در r_j، وزن برابر است با نمایی منفی مجذور فاصلهٔ نقشه تقسیم بر دو سیگما مربع. در خود برنده وزن یک است و با فاصلهٔ شبکه نرم کم می‌شود. هیچ برش سختی وجود ندارد. آن را با همسایگی شعاعی مقایسه کنید: آنجا همهٔ خانه‌های داخل شعاع وزن یک و خانه‌های بیرون وزن صفر می‌گیرند. در به‌روزرسانی گاوسی، نرخ یادگیری آلفا در وزن h ضرب می‌شود؛ پس خانه‌های دور هم کمی حرکت می‌کنند و حرکت‌ها همه‌یا‌هیچ نیستند."),
        ("gauss_sched", "دو برنامه فرایند را کنترل می‌کنند. آلفا از 0.35 شروع می‌شود و به 0.04 می‌رسد. سیگما از 2.5 خانه شروع می‌شود و به 0.35 خانه می‌رسد. هر دو با پیشرفت، یعنی t تقسیم بر total منهای 1، خطی تغییر می‌کنند. اول سیگما پهن است و خانه‌های دور را هم هماهنگ می‌کند؛ آخر سیگما کمتر از یک خانه است و هر مشاهده فقط همسایگی محلی را دقیق می‌کند."),
        ("mesh_data", "این دادهٔ واقعی مثال است: دویست و بیست نقطهٔ یکنواخت در مربع واحد. مختصات نقشه یک شبکهٔ پنج در پنج به ترتیب سطری با بیست و پنج سطر است. پیش‌نمونه‌های اولیه از پنج مقدار خطی بین 0.4 و 0.6 برای دو مختصات ساخته می‌شوند. آموزش سی و پنج دوره و در مجموع هفت هزار و هفتصد به‌روزرسانی برخط دارد. چون مش اولیه فقط مربع کوچک مرکزی را می‌پوشاند، گسترش آن روی کل مربع به‌خوبی دیده می‌شود."),
        ("mesh_step", "یک به‌روزرسانی واقعی را ببینید. یک نقطهٔ x نمونه‌گیری می‌شود. BMU پیش‌نمونه‌ای است که در فضای ویژگی به x نزدیک‌تر است. پنل راست وزن‌های گاوسی را روی شبکهٔ پنج در پنج برای سیگمای فعلی نشان می‌دهد: در برنده روشن‌ترین و با فاصله نرم کم‌رنگ‌تر. هر خانه به اندازهٔ آلفا ضربدر وزن خودش به سمت x حرکت می‌کند. برخلاف شعاع سخت، کل شبکه به‌روزرسانی کوچکی می‌گیرد."),
        ("mesh_training", "در طول آموزش، مش از مربع کوچک مرکزی به سمت لبه‌های ابر داده باز می‌شود و با آن خم می‌شود. خطوط شبکه همان ترتیب و اتصال را نگه می‌دارند، ولی طول و زاویه‌شان تغییر می‌کند. برنامه‌های کاهش انعطاف را کم می‌کنند: حرکت‌های بزرگ اول رخ می‌دهند و گام‌های بعدی اصلاح‌های کوچک محلی انجام می‌دهند."),
        ("mesh_result", "سه تصویر مش اولیه، وضعیت بعد از دورهٔ هیجدهم و مش نهایی را نشان می‌دهند. نتیجه مربع را پوشش می‌دهد و ساختار شبکه‌ای خود را نگه می‌دارد. این همکاری همسایگی است، نه تضمین نقشهٔ بدون اعوجاج: مش هنوز می‌تواند کشیده و بریده شود."),
    ],
    "scenes": [
        {
            "id": "title", "start": 0, "end": 7,
            "slide": ["Two-Dimensional SOM and the Gaussian Neighbourhood", "A 5×5 mesh of 25 prototypes over 220 points in a square"],
            "cues": [
                (0.5, 3.4, "در این ویدیو یک SOM دوبعدی با شبکهٔ پنج در پنج روی نقاط یک مربع را می‌بینیم."),
                (3.6, 6.8, "نکتهٔ اصلی، تفاوت همسایگی گاوسی با همسایگی شعاعی سخت است."),
            ],
        },
        {
            "id": "model2d", "start": 7, "end": 33,
            "slide": ["A 2-D map over a 2-D cloud", "Map coordinates are fixed integers · prototypes move in feature space"],
            "cues": [
                (7.4, 12.8, "فضای نقشه یک شبکهٔ پنج در پنج است با مختصات صحیح ثابت از صفر تا چهار."),
                (13.0, 18.4, "هر خانه یک پیش‌نمونه در فضای ویژگی دوبعدی دارد."),
                (18.6, 24.0, "در ابتدا مش منظم فقط مربع مرکزی از 0.4 تا 0.6 را پوشش می‌دهد."),
                (24.2, 32.4, "همسایگی هر خانه روی شبکه تعریف می‌شود و در طول آموزش تغییر نمی‌کند."),
            ],
        },
        {
            "id": "gaussian", "start": 33, "end": 67,
            "slide": ["Gaussian neighbourhood", "h decays smoothly with map distance · no hard cutoff"],
            "cues": [
                (33.4, 39.4, "وزن هر خانه با رابطهٔ گاوسی روی تصویر، از مجذور فاصلهٔ نقشه تا برنده تعیین می‌شود."),
                (39.6, 45.6, "در خود برنده وزن یک است و با دور شدن روی شبکه نرم کم می‌شود."),
                (45.8, 52.0, "برخلاف شعاع سخت، هیچ برش ناگهانی وجود ندارد؛ همهٔ خانه‌ها وزن کوچک می‌گیرند."),
                (52.2, 59.2, "به‌روزرسانی هر خانه برابر آلفا ضربدر وزن همان خانه ضربدر اختلاف x و پیش‌نمونه است."),
                (59.4, 66.6, "پس همسایه‌های دور هم کمی حرکت می‌کنند، نه اینکه فقط داخل شعاع حرکت کنند."),
            ],
        },
        {
            "id": "gauss_sched", "start": 67, "end": 89,
            "slide": ["Learning rate and neighbourhood width", "α: 0.35 → 0.04 · σ: 2.5 → 0.35 cells"],
            "cues": [
                (67.4, 73.0, "آلفا از 0.35 شروع می‌شود و به 0.04 می‌رسد."),
                (73.2, 79.0, "سیگما پهنای همسایگی است و از 2.5 خانه به 0.35 خانه می‌رسد."),
                (79.2, 84.4, "هر دو با پیشرفت t تقسیم بر total منهای 1 خطی تغییر می‌کنند."),
                (84.6, 88.6, "اول همکاری گسترده و بعد تنظیم محلی و دقیق انجام می‌شود."),
            ],
        },
        {
            "id": "mesh_data", "start": 89, "end": 115,
            "slide": ["The mesh experiment", "220 uniform points · 5×5 map · 35 epochs · 7700 updates"],
            "cues": [
                (89.4, 95.0, "داده ۲۲۰ نقطهٔ یکنواخت در مربع واحد است."),
                (95.2, 101.0, "مختصات نقشه یک شبکهٔ ۵ در ۵ است و ۲۵ پیش‌نمونه دارد."),
                (101.2, 107.2, "پیش‌نمونه‌های اولیه مش منظمی در مربع مرکزی از 0.4 تا 0.6 می‌سازند."),
                (107.4, 114.4, "آموزش با ۳۵ دوره در مجموع ۷۷۰۰ به‌روزرسانی دارد."),
            ],
        },
        {
            "id": "mesh_step", "start": 115, "end": 149,
            "slide": ["One Gaussian update", "BMU in feature space · weights h on the 5×5 grid"],
            "cues": [
                (115.4, 121.0, "یک نقطهٔ x نمونه‌گیری می‌شود و نزدیک‌ترین پیش‌نمونه برنده است."),
                (121.2, 127.6, "پنل راست وزن گاوسی همهٔ خانه‌های شبکه را برای سیگمای فعلی نشان می‌دهد."),
                (127.8, 134.4, "وزن در برنده بیشترین است و با فاصلهٔ شبکه نرم کم می‌شود."),
                (134.6, 141.0, "هر خانه به اندازهٔ آلفا ضربدر وزن خودش به سمت x جابه‌جا می‌شود."),
                (141.2, 148.4, "پس کل شبکه به‌روزرسانی کوچکی می‌گیرد، نه فقط خانه‌های داخل یک شعاع."),
            ],
        },
        {
            "id": "mesh_training", "start": 149, "end": 193,
            "slide": ["Training the mesh", "The mesh expands from the centre and adapts to the square cloud"],
            "cues": [
                (149.4, 155.4, "در طول آموزش، مش از مرکز به سمت لبه‌های مربع باز می‌شود."),
                (155.6, 161.8, "خطوط شبکه همان اتصال و ترتیب خود را نگه می‌دارند."),
                (162.0, 168.0, "طول و زاویهٔ خطوط تغییر می‌کند تا مش با ابر داده سازگار شود."),
                (168.2, 174.6, "اول حرکت‌های گسترده رخ می‌دهند چون سیگما و آلفا بزرگ‌ترند."),
                (174.8, 181.0, "با کوچک شدن آن‌ها، گام‌های بعدی اصلاح‌های محلی و کوچک‌اند."),
                (181.2, 186.2, "مش می‌تواند کشیده و بریده شود، ولی همسایگی شبکه ثابت می‌ماند."),
                (186.4, 192.4, "این همان همکاری همسایگی است که نظم نقشه را می‌سازد."),
            ],
        },
        {
            "id": "mesh_result", "start": 193, "end": 217,
            "slide": ["Result: initial · after epoch 18 · final", "Regular mesh adapts to the square · distortion is possible"],
            "cues": [
                (193.4, 198.6, "سه تصویر مش اولیه، مش میانی و مش نهایی را از اجرای واقعی نشان می‌دهند."),
                (198.8, 204.6, "مش نهایی مربع را پوشش می‌دهد و ساختار شبکه‌ای خود را حفظ کرده است."),
                (204.8, 210.4, "مش مثل خوشه‌بندی معمولی به خوشه‌های بی‌ربط تقسیم نمی‌شود."),
                (210.6, 216.4, "ولی SOM حفظ بدون اعوجاج را تضمین نمی‌کند؛ مش می‌تواند کشیده و کج شود."),
            ],
        },
    ],
}
