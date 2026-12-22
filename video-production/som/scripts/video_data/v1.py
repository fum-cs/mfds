VIDEO = {
    "key": "video1",
    "comp": "SomFundamentalsV",
    "filename": "01-som-fundamentals-v-example",
    "title_en": "SOM Fundamentals and the V-Shaped Example",
    "title_fa": "مبانی نقشهٔ خودسازمانده و مثال دادهٔ V‌شکل",
    "thumb_time": 240,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb",
    "tags": ["Self-Organizing Map", "SOM", "Kohonen map", "unsupervised learning", "BMU",
             "neighbourhood update", "V-shaped data", "prototypes", "machine learning",
             "نقشه خودسازمانده", "یادگیری بدون نظارت", "واحد برنده"],
    "objectives": [
        "Distinguish feature space from map space.",
        "Define prototype, best-matching unit (BMU), and map neighbourhood.",
        "Write the hard-radius online update rule and explain each term.",
        "Explain why the learning rate and neighbourhood radius decrease.",
        "Interpret how a 1-D chain adapts to an upright V-shaped cloud, including stretching and folding.",
    ],
    "description_en": (
        "A silent instructional video (English on-screen content, Persian subtitles) that introduces the "
        "Self-Organizing Map (SOM): the fixed map grid, prototypes in feature space, the best-matching unit, "
        "the neighbourhood update rule, and the learning-rate and radius schedules. It then applies the method "
        "to an upright V-shaped dataset with a 20-node one-dimensional chain from the MFDS course notebook.\n\n"
        "Course page: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "Notebook: https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb\n"
        "Source and licence: MFDS course materials, Computer Science Department, Ferdowsi University of Mashhad "
        "(CC0 per repository notice)."
    ),
    "description_fa": (
        "ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که نقشهٔ خودسازمانده (SOM) را معرفی می‌کند: "
        "شبکهٔ ثابت نقشه، پیش‌نمونه‌ها در فضای ویژگی، واحد برنده (BMU)، قاعدهٔ به‌روزرسانی همسایگی و برنامهٔ کاهش نرخ "
        "یادگیری و شعاع همسایگی. سپس روش روی دادهٔ V‌شکل با زنجیرهٔ یک‌بعدی ۲۰ گره‌ای از درس MFDS اجرا می‌شود.\n\n"
        "صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "مخزن درس: https://github.com/fum-cs/mfds\n"
        "منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد (CC0 طبق اعلام مخزن)."
    ),
    "attribution": (
        "Course material: MFDS (Mathematical Foundations of Data Science), Department of Computer Science, "
        "Ferdowsi University of Mashhad; instructor Mahmood Amintoosi. Notebook: Self-Organizing-Maps.ipynb. "
        "Repository notice states CC0 licensing. Visuals and animations generated from the notebook's exact code."
    ),
    "narration_en": [
        ("title", "Self-organizing maps are unsupervised models that arrange prototypes on a fixed, low-dimensional grid. In this video we build the model step by step and then watch a one-dimensional chain organize a V-shaped cloud."),
        ("model", "There are two spaces to keep apart. Map space is a fixed grid of cells; its integer coordinates never move. Feature space is the data space, where each cell owns a prototype vector that does move. Every cell sees the whole input vector, and the grid decides which units are neighbours."),
        ("bmu", "For one observation x, we measure the distance from x to every prototype in feature space. The prototype with the smallest distance wins the competition. We call its cell the best-matching unit, or BMU, and write j-star equals arg-min over k of the distance from x to m-k."),
        ("update", "Now only the winner and its neighbours on the map move. The learning rate epsilon sets the size of the step, and the neighbourhood function h decides how much each map neighbour moves. With a hard-radius neighbourhood, h equals one inside radius r and zero outside. Every selected prototype moves toward x by the same rule: old position plus epsilon times the gap between x and the old position."),
        ("schedules", "Both controls shrink during training. Epsilon goes linearly from one to zero. The radius starts at R-zero and falls linearly. Early on, a large radius lets many cells share each observation and builds global order. Late in training, the radius falls below one grid step, so mainly local refinement remains."),
        ("v-data", "Here is the first example. We generate one hundred fifty points around an upright V. For each point, u is the height along an arm and side chooses the left or right arm. Small Gaussian noise widens the two arms. The vertex is at the bottom, and the arms open upward. The algorithm receives no arm labels."),
        ("v-setup", "The map is a chain of twenty nodes, with map coordinates zero to nineteen. The initial prototypes form a horizontal segment from x-one equals zero to one at x-two equals zero. Notice that map order and feature-space position are independent: the grid order stays fixed while the chain is free to bend."),
        ("v-step", "Take one real update from the run, using the notebook's random seed three. A random observation x is selected. The nearest chain node is the BMU. With radius r at this moment, the winner and the chain nodes within map distance r are updated toward x. The winner moves most, while nodes outside the radius stay fixed."),
        ("v-training", "Repeating this small update bends the chain toward the data. Broad early updates open the chain into two branches. As the radius shrinks, the branches settle onto the two arms. Nodes that are neighbours along the chain tend to stay close in feature space, but this is a tendency, not a guarantee."),
        ("v-result", "The three panels compare the initial, middle, and final chain from the actual training run. The chain now follows the V, while its node order is kept. It also stretches and keeps a short folded bridge near the vertex. That distortion is real SOM behaviour: the map can stretch, compress, or fold, so topology is encouraged rather than guaranteed."),
    ],
    "narration_fa": [
        ("title", "نقشهٔ خودسازمانده یک روش بدون نظارت است که پیش‌نمونه‌ها را روی یک شبکهٔ ثابت و کم‌بعد می‌چیند. در این ویدیو مدل را مرحله‌به‌مرحله می‌سازیم و سپس می‌بینیم یک زنجیرهٔ یک‌بعدی چگونه ابر دادهٔ V‌شکل را سازمان می‌دهد."),
        ("model", "دو فضا را باید جدا نگه داریم. فضای نقشه یک شبکهٔ ثابت از خانه‌هاست و مختصات آن هرگز جابه‌جا نمی‌شود. فضای ویژگی فضای داده‌هاست؛ هر خانه یک بردار پیش‌نمونه دارد که آن تغییر می‌کند. هر خانه کل بردار ورودی را می‌بیند و شبکه مشخص می‌کند کدام واحدها همسایه‌اند."),
        ("bmu", "برای یک مشاهدهٔ x، فاصلهٔ x تا همهٔ پیش‌نمونه‌ها را در فضای ویژگی حساب می‌کنیم. پیش‌نمونه‌ای که کمترین فاصله را دارد برنده می‌شود. به خانهٔ آن واحد برنده یا BMU می‌گوییم و می‌نویسیم j ستاره برابر است با argmin فاصلهٔ x تا m-k."),
        ("update", "اکنون فقط برنده و همسایه‌هایش روی نقشه حرکت می‌کنند. نرخ یادگیری اپسیلون اندازهٔ گام را تعیین می‌کند و تابع همسایگی h مشخص می‌کند هر همسایه چقدر حرکت کند. در همسایگی شعاعی سخت، h داخل شعاع r برابر یک و بیرون آن صفر است. هر پیش‌نمونهٔ انتخاب‌شده با یک قاعده به سمت x می‌رود: جای قبلی به‌اضافهٔ اپسیلون ضربدر اختلاف x و جای قبلی."),
        ("schedules", "هر دو کنترل در طول آموزش کوچک می‌شوند. اپسیلون به‌صورت خطی از یک به صفر می‌رسد و شعاع از R صفر شروع می‌شود و خطی کم می‌شود. در ابتدا شعاع بزرگ باعث می‌شود خانه‌های زیادی در هر مشاهده شریک باشند و نظم کلی ساخته شود. در پایان شعاع کمتر از یک گام شبکه می‌شود و بیشتر تنظیم محلی می‌ماند."),
        ("v-data", "این مثال اول است. صد و پنجاه نقطه دور یک V عمودی تولید می‌کنیم. برای هر نقطه u ارتفاع روی بازو است و side بازوی چپ یا راست را انتخاب می‌کند. نویز گاوسی کوچک دو بازو را پهن‌تر می‌کند. رأس پایین است و بازوها به بالا باز می‌شوند. الگوریتم هیچ برچسبی از بازوها دریافت نمی‌کند."),
        ("v-setup", "نقشه یک زنجیرهٔ بیست‌گرهی است با مختصات صفر تا نوزده. پیش‌نمونه‌های اولیه یک پاره‌خط افقی از x یک برابر صفر تا یک با x دو برابر صفر می‌سازند. دقت کنید ترتیب روی نقشه و جایگاه در فضای ویژگی مستقل‌اند: ترتیب شبکه ثابت می‌ماند ولی زنجیره می‌تواند خم شود."),
        ("v-step", "یک به‌روزرسانی واقعی از اجرای کد با بذر تصادفی سه درس را می‌بینیم. یک مشاهدهٔ تصادفی x انتخاب می‌شود. نزدیک‌ترین گره زنجیره BMU است. با شعاع r در این لحظه، برنده و گره‌های داخل فاصلهٔ نقشه‌ای r به سمت x به‌روزرسانی می‌شوند. برنده بیشتر حرکت می‌کند و گره‌های بیرون شعاع ثابت می‌مانند."),
        ("v-training", "تکرار این به‌روزرسانی کوچک زنجیره را به سمت داده خم می‌کند. به‌روزرسانی‌های گستردهٔ اولیه زنجیره را به دو شاخه باز می‌کنند. با کوچک شدن شعاع، شاخه‌ها روی دو بازو قرار می‌گیرند. گره‌هایی که روی زنجیره همسایه‌اند معمولاً در فضای ویژگی هم نزدیک می‌مانند، اما این یک گرایش است نه تضمین."),
        ("v-result", "سه تصویر زنجیرهٔ اولیه، میانی و نهایی را از اجرای واقعی مقایسه می‌کنند. زنجیره حالا شکل V را دنبال می‌کند و ترتیب گره‌ها حفظ شده است. زنجیره کشیده می‌شود و نزدیک رأس یک پل کوتاه تاخورده هم دارد. این اعوجاج رفتار واقعی SOM است: نقشه می‌تواند کشیده، فشرده یا تاخورده شود؛ پس حفظ توپولوژی تشویق می‌شود ولی تضمین نمی‌شود."),
    ],
    "scenes": [
        {
            "id": "title", "start": 0, "end": 7,
            "slide": ["Self-Organizing Maps", "Model, BMU, neighbourhood update, and the V-shaped example"],
            "cues": [
                (0.5, 3.4, "نقشهٔ خودسازمانده داده‌ها را روی یک شبکهٔ ثابت و کم‌بعد سازمان می‌دهد."),
                (3.6, 6.8, "در این ویدیو مدل را می‌سازیم و سپس زنجیره‌ای یک‌بعدی را روی دادهٔ V‌شکل می‌بینیم."),
            ],
        },
        {
            "id": "model", "start": 7, "end": 33,
            "slide": ["Two spaces: map and feature", "Map coordinates are fixed · prototype vectors live in feature space"],
            "cues": [
                (7.4, 12.0, "دو فضا داریم: فضای نقشه که شبکهٔ ثابت خانه‌هاست، و فضای ویژگی که داده‌ها در آن‌اند."),
                (12.2, 17.4, "هر خانهٔ شبکه یک بردار پیش‌نمونه در فضای ویژگی دارد."),
                (17.6, 23.2, "مختصات خانه‌ها روی نقشه هرگز تغییر نمی‌کند؛ فقط بردارهای پیش‌نمونه جابه‌جا می‌شوند."),
                (23.4, 28.0, "همسایگی روی شبکه تعریف می‌شود، نه در فضای داده."),
                (28.2, 32.6, "شبکه می‌تواند کشیده یا خم شود؛ حفظ کامل توپولوژی تضمین نشده است."),
            ],
        },
        {
            "id": "bmu", "start": 33, "end": 55,
            "slide": ["The Best-Matching Unit (BMU)", "The prototype closest to the observation in feature space"],
            "cues": [
                (33.4, 38.0, "برای مشاهدهٔ x فاصلهٔ آن را تا همهٔ پیش‌نمونه‌ها در فضای ویژگی حساب می‌کنیم."),
                (38.2, 43.6, "پیش‌نمونه‌ای که کمترین فاصله را دارد برنده می‌شود؛ به خانهٔ آن BMU می‌گوییم."),
                (43.8, 49.0, "رابطهٔ آن j ستاره برابر است با argmin فاصلهٔ x تا m-k."),
                (49.2, 54.6, "فاصله همیشه در فضای ویژگی سنجیده می‌شود، نه روی شبکهٔ نقشه."),
            ],
        },
        {
            "id": "update", "start": 55, "end": 89,
            "slide": ["Neighbourhood update", "The winner and its grid neighbours move toward x"],
            "cues": [
                (55.4, 60.6, "پس از یافتن برنده، همسایه‌های آن روی شبکه هم در یادگیری شرکت می‌کنند."),
                (60.8, 66.6, "اپسیلون نرخ یادگیری است و اندازهٔ گام حرکت را کنترل می‌کند."),
                (66.8, 72.6, "تابع h فاصلهٔ نقشه‌ای را به میزان تأثیر همسایگی تبدیل می‌کند."),
                (72.8, 78.6, "در همسایگی شعاعی، همهٔ گره‌های داخل شعاع r با ضریب یک حرکت می‌کنند."),
                (78.8, 84.2, "عبارت x منهای m-k جهت حرکت از جای فعلی به سمت مشاهده است."),
                (84.4, 88.6, "برنده و همسایه‌هایش به سمت x می‌روند و بقیه دست‌نخورده می‌مانند."),
            ],
        },
        {
            "id": "schedules", "start": 89, "end": 107,
            "slide": ["Learning rate and neighbourhood radius", "Broad cooperation first, local refinement later"],
            "cues": [
                (89.4, 94.4, "نرخ یادگیری اپسیلون به‌صورت خطی از یک به صفر کم می‌شود."),
                (94.6, 100.2, "شعاع همسایگی از R صفر شروع می‌شود و تا پایان آموزش خطی کاهش می‌یابد."),
                (100.4, 106.6, "اول شعاع بزرگ نظم کلی می‌سازد؛ آخر شعاع کوچک تنظیم محلی را دقیق می‌کند."),
            ],
        },
        {
            "id": "v-data", "start": 107, "end": 131,
            "slide": ["The V-shaped data", "150 observations · upright V · apex at the bottom"],
            "cues": [
                (107.4, 112.6, "مثال اول: صد و پنجاه نقطه دور دو بازوی یک V عمودی تولید می‌کنیم."),
                (112.8, 118.0, "u ارتفاع روی بازو است و side بازوی چپ یا راست را انتخاب می‌کند."),
                (118.2, 123.4, "نویز گاوسی کوچک دو بازو را پهن‌تر می‌کند."),
                (123.6, 130.4, "رأس پایین است و بازوها به بالا باز می‌شوند؛ الگوریتم هیچ برچسبی از بازوها ندارد."),
            ],
        },
        {
            "id": "v-setup", "start": 131, "end": 155,
            "slide": ["Map space vs feature space", "20-node 1-D chain · horizontal initial prototypes"],
            "cues": [
                (131.4, 136.8, "نقشه یک زنجیرهٔ یک‌بعدی از بیست گره است؛ مختصات آن‌ها صفر تا نوزده است."),
                (137.0, 142.4, "در فضای نقشه، همسایگی هر گره گره‌های مجاور همان زنجیره است."),
                (142.6, 148.0, "پیش‌نمونه‌های اولیه یک پاره‌خط افقی در فضای ویژگی می‌سازند."),
                (148.2, 154.6, "ترتیب زنجیره ثابت است، ولی جایگاه پیش‌نمونه‌ها می‌تواند خم و کشیده شود."),
            ],
        },
        {
            "id": "v-step", "start": 155, "end": 187,
            "slide": ["One online update on the V", "Sample x → BMU → move the winner and its map neighbours"],
            "cues": [
                (155.4, 160.8, "یک به‌روزرسانی واقعی از اجرای کد با بذر تصادفی سه درس را می‌بینیم."),
                (161.0, 166.4, "یک مشاهدهٔ تصادفی x انتخاب می‌شود و گره نزدیک‌تر به آن برنده است."),
                (166.6, 172.4, "شعاع r مشخص می‌کند کدام گره‌های زنجیره همراه برنده به‌روز شوند."),
                (172.6, 178.8, "گره‌های داخل شعاع به اندازهٔ اپسیلون به سمت x جابه‌جا می‌شوند."),
                (179.0, 186.6, "برنده بیشترین حرکت را دارد و گره‌های بیرون شعاع دست‌نخورده می‌مانند."),
            ],
        },
        {
            "id": "v-training", "start": 187, "end": 227,
            "slide": ["Training the chain", "Local neighbourhood updates produce global organization"],
            "cues": [
                (187.4, 193.0, "تکرار این به‌روزرسانی‌های کوچک زنجیره را کم‌کم به سمت ابر داده خم می‌کند."),
                (193.2, 199.0, "به‌روزرسانی‌های گستردهٔ اولیه زنجیره را به دو شاخه باز می‌کنند."),
                (199.2, 205.0, "با کوچک شدن شعاع، هر شاخه روی یک بازوی V قرار می‌گیرد."),
                (205.2, 211.6, "گره‌های همسایه در زنجیره معمولاً در فضای ویژگی هم نزدیک می‌مانند."),
                (211.8, 217.6, "این نظم از همکاری همسایه‌ها می‌آید، نه از دانستن شکل داده."),
                (217.8, 226.4, "در مراحل آخر، شعاع کوچک فقط تنظیم‌های محلی و ظریف را انجام می‌دهد."),
            ],
        },
        {
            "id": "v-result", "start": 227, "end": 251,
            "slide": ["Result: initial · middle · final", "Order is preserved; the chain bends and stretches"],
            "cues": [
                (227.4, 232.8, "سه تصویر زنجیرهٔ اولیه، میانی و نهایی را از اجرای واقعی مقایسه می‌کنند."),
                (233.0, 238.6, "زنجیره شکل V را دنبال می‌کند و ترتیب گره‌ها حفظ شده است."),
                (238.8, 244.4, "نزدیک رأس یک پل کوتاه تاخورده هم دیده می‌شود."),
                (244.6, 250.6, "پس SOM توپولوژی را تشویق می‌کند ولی حفظ بدون اعوجاج را تضمین نمی‌کند."),
            ],
        },
    ],
}
