VIDEO = {
    "key": "video1",
    "comp": "SomFundamentalsV",
    "filename": "01-som-fundamentals-v-example",
    "narration_slug": "01-som-fundamentals",
    "title_en": "SOM Fundamentals and the V-Shaped Example",
    "title_fa": "مبانی نقشهٔ خودسازمانده و مثال دادهٔ V‌شکل",
    "thumb_time": 260,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb",
    "tags": ["Self-Organizing Map", "SOM", "Kohonen map", "unsupervised learning", "BMU",
             "neighbourhood update", "V-shaped data", "prototypes", "machine learning",
             "نقشه خودسازمانده", "یادگیری بدون نظارت", "واحد برنده"],
    "objectives": [
        "Explain what a Self-Organizing Map is and where it is used.",
        "Distinguish feature space from map space.",
        "Define prototype, best-matching unit (BMU), and map neighbourhood.",
        "Write the hard-radius online update rule and explain each term.",
        "Explain why the learning rate and neighbourhood radius decrease.",
        "Interpret how a 1-D chain adapts to an upright V-shaped cloud, including stretching and folding.",
    ],
    "description_en": (
        "A silent instructional video (English on-screen content, Persian subtitles) that introduces the "
        "Self-Organizing Map (SOM) as an unsupervised method developed by Teuvo Kohonen in the early 1980s. "
        "It explains the fixed map grid, prototypes in feature space, the best-matching unit, the "
        "neighbourhood update rule, and the learning-rate and radius schedules. It then applies the method "
        "to an upright V-shaped data set with an 11-node one-dimensional chain initialized as a horizontal "
        "line at height 0.5. An optional second run with a different random visit order shows that the chain "
        "can twist near the vertex.\n\n"
        "Course page: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "Notebook: https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb\n"
        "Source and licence: MFDS course materials, Computer Science Department, Ferdowsi University of Mashhad "
        "(CC0 per repository notice)."
    ),
    "description_fa": (
        "ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که نقشهٔ خودسازمانده (SOM) را به‌عنوان "
        "یک روش یادگیری بدون‌نظارت، معرفی‌شده توسط تیوو کوهونن در اوایل دههٔ ۱۹۸۰، معرفی می‌کند: شبکهٔ ثابت نقشه، "
        "پیش‌نمونه‌ها در فضای ویژگی، واحد برنده (BMU)، قاعدهٔ به‌روزرسانی همسایگی و برنامهٔ کاهش نرخ یادگیری و شعاع. "
        "سپس روش روی دادهٔ V‌شکل با زنجیرهٔ یک‌بعدی یازده‌گرهی اجرا می‌شود که به‌صورت پاره‌خط افقی در ارتفاع 0.5 "
        "مقداردهی اولیه شده است. یک اجرای اختیاری دیگر با ترتیب تصادفی متفاوت نشان می‌دهد که زنجیره می‌تواند نزدیک "
        "رأس پیچ بخورد.\n\n"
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
        ("title", "Self-organizing maps, or SOMs, are a powerful way to turn complex, high-dimensional observations into an ordered picture. In this video, we build the main ideas of the model, and then we follow a concrete example: a one-dimensional chain of prototypes that learns to organize an upright V-shaped data cloud."),
        ("intro", "A self-organizing map is an unsupervised learning method. We give it observations without labels, and it finds structure on its own. The method was developed by Teuvo Kohonen in the early 1980s, and it is still valued for a simple reason: it organizes high-dimensional observations while trying to keep neighbouring units close in meaning. As a result, it is useful for exploratory data analysis, for organizing patterns, and for visualizing complex data sets."),
        ("model", "The model has two spaces, and it is worth keeping them separate. Map space is a fixed grid of cells. Its coordinates never move. Feature space is the space of the data; every grid cell owns a prototype vector there, and those vectors change during training. Neighbours are defined only by the grid, not by distance in the data space. Because the grid stays fixed while prototypes move, the map can stretch, compress or even fold; topology is encouraged, not guaranteed."),
        ("bmu", "Learning starts with a single observation x. We compare x with every prototype in feature space and choose the closest one. That prototype's cell is the best-matching unit, or BMU. In symbols, j-star is the index that minimizes the distance between x and m-k. Notice that the distance is measured in feature space, not on the map grid."),
        ("update", "Once the winner is known, it moves toward x together with its map neighbours. The learning rate epsilon sets the step size, and the neighbourhood function h decides how strongly each grid neighbour follows. With a hard-radius neighbourhood, h is one for every cell within map distance r and zero outside. Every selected prototype uses the same rule: old position plus epsilon times the gap between x and the old position. The winner and nearby cells move; cells outside the radius stay fixed."),
        ("schedules", "Two controls decrease during training. The learning rate falls linearly from one to zero. The neighbourhood radius starts at R-zero and also falls linearly, reaching zero exactly on the last update. Early on, a large radius lets many cells learn from each observation and creates global order. Later, the radius becomes smaller than one grid step, so only local refinement remains."),
        ("v-data", "Now to the first example. We generate one hundred fifty observations around an upright V. The vertex sits at the bottom and the two arms open upward. The variable u gives the height along an arm, and side chooses the left or right arm. Small Gaussian noise widens the two arms. The algorithm receives the points only; it is never told which arm a point belongs to."),
        ("v-setup", "The map is a one-dimensional chain of eleven nodes. The array node_v stores their fixed map coordinates, from zero to ten. The initial prototypes are stored in M0_v; they form a horizontal segment at height zero point five, from x equals minus zero point five to plus zero point five. This shows the difference between the two roles: node_v defines the fixed chain order, while M0_v contains the prototype positions that can bend and move in feature space."),
        ("v-step", "Here is one real update from training. A random observation x is drawn. The closest node in feature space becomes the BMU. With the current radius r, the winner and the chain nodes within map distance r are selected. Each selected node moves toward x by epsilon times the gap. The winner moves the most at this early step; nodes outside the radius keep their positions."),
        ("v-training", "Repeating this small update bends the chain toward the data. Broad early updates open the chain into two branches. As the radius shrinks, each branch settles onto one arm of the V. Neighbouring nodes along the chain tend to remain close in feature space, because the map neighbourhood makes them cooperate. This is a tendency created by the algorithm, not a guarantee."),
        ("v-result", "The three panels compare the initial chain, the state after twenty epochs, and the final chain. The result follows the V closely and keeps the order of the eleven nodes; the chain stretches to cover the arms and bends sharply near the vertex. The map is still a one-dimensional chain: its order is fixed, while its shape in feature space is learned."),
        ("v-compare", "Finally, a short comparison. We run the same data and the same algorithm again, but the observations are visited in a different random order. The chain still follows the V and keeps its node order, yet near the vertex it twists and folds noticeably. This is not a different algorithm; it is the same SOM on a different random path. It reminds us that SOM encourages neighbourhood preservation but does not guarantee a distortion-free map."),
    ],
    "narration_fa": [
        ("title", "نقشهٔ خودسازمانده یا SOM یک روش یادگیری بدون‌نظارت است که مشاهده‌های پیچیده را روی یک شبکهٔ کوچک و منظم سازمان می‌دهد. در این ویدیو ابتدا ایدهٔ اصلی مدل را می‌سازیم و بعد با یک مثال مشخص پیش می‌رویم: زنجیره‌ای یک‌بعدی از پیش‌نمونه‌ها که یاد می‌گیرد داده‌های V‌شکل را مرتب کند."),
        ("intro", "SOM چیست؟ یک روش یادگیری بدون‌نظارت است؛ یعنی داده‌ها را بدون برچسب یا پاسخ درست به الگوریتم می‌دهیم و خودش ساختار را پیدا می‌کند. این روش را تیوو کوهونن در اوایل دههٔ ۱۹۸۰ معرفی کرد. هدف آن است که مشاهده‌های چندبعدی را طوری سازمان دهد که واحدهای مجاور روی نقشه، نمایش‌دهندهٔ الگوهای نزدیک به هم باشند. به همین دلیل در تحلیل اکتشافی داده‌ها، سازمان‌دهی الگوها و مصورسازی داده‌های پیچیده کاربرد دارد."),
        ("model", "مدل دو فضا دارد و مهم است که این دو را با هم اشتباه نگیریم. فضای نقشه یک شبکهٔ ثابت از خانه‌هاست؛ مختصات آن هرگز جابه‌جا نمی‌شود. فضای ویژگی فضای داده‌هاست؛ هر خانه یک بردار پیش‌نمونه در این فضا دارد و همین بردارها در طول آموزش تغییر می‌کنند. همسایگی فقط با شبکه تعیین می‌شود، نه با فاصله در فضای داده. چون شبکه ثابت می‌ماند و پیش‌نمونه‌ها حرکت می‌کنند، نقشه می‌تواند کشیده، فشرده یا حتی تاخورده شود. پس حفظ توپولوژی تشویق می‌شود، ولی تضمین نمی‌شود."),
        ("bmu", "آموزش با یک مشاهدهٔ x شروع می‌شود. فاصلهٔ x را با همهٔ پیش‌نمونه‌ها در فضای ویژگی می‌سنجیم و نزدیک‌ترین پیش‌نمونه را انتخاب می‌کنیم. خانهٔ آن پیش‌نمونه، واحد برنده یا BMU است. در رابطهٔ روی تصویر، j* شاخصی است که فاصلهٔ x تا m_k را کمینه می‌کند. دقت کنید این فاصله در فضای ویژگی اندازه‌گیری می‌شود، نه روی شبکهٔ نقشه."),
        ("update", "وقتی برنده مشخص شد، برنده و همسایه‌های آن روی نقشه به سمت x حرکت می‌کنند. نرخ یادگیری اپسیلون اندازهٔ گام را تعیین می‌کند و تابع همسایگی h مشخص می‌کند هر همسایهٔ نقشه چقدر در یادگیری شریک شود. در همسایگی شعاعی سخت، h برای همهٔ خانه‌های داخل فاصلهٔ نقشه‌ای r برابر یک و برای بیرون آن صفر است. هر پیش‌نمونهٔ انتخاب‌شده با یک قاعدهٔ یکسان به‌روز می‌شود: جای قبلی به‌اضافهٔ اپسیلون ضربدر اختلاف x و جای قبلی. برنده و خانه‌های نزدیک حرکت می‌کنند و خانه‌های بیرون شعاع ثابت می‌مانند."),
        ("schedules", "دو کنترل در طول آموزش کم می‌شوند. نرخ یادگیری اپسیلون به‌صورت خطی از یک به صفر می‌رسد. شعاع همسایگی از R0 شروع می‌شود و خطی کم می‌شود، طوری که دقیقاً در آخرین به‌روزرسانی صفر می‌شود. در ابتدا شعاع بزرگ است و خانه‌های زیادی از هر مشاهده یاد می‌گیرند؛ همین کار نظم کلی را می‌سازد. در مراحل آخر شعاع از یک گام شبکه کوچک‌تر می‌شود و فقط اصلاح محلی باقی می‌ماند."),
        ("v-data", "حالا مثال اول را ببینیم. صد و پنجاه مشاهده در اطراف یک V قائم تولید می‌کنیم. رأس V در پایین است و دو بازو به سمت بالا باز می‌شوند. متغیر u ارتفاع نقطه در امتداد بازو را مشخص می‌کند و side تعیین می‌کند نقطه روی بازوی چپ است یا راست. نویز گاوسی کوچک دو بازو را کمی پهن می‌کند. الگوریتم فقط نقطه‌ها را می‌بیند و هیچ‌وقت به آن گفته نمی‌شود هر نقطه متعلق به کدام بازوست."),
        ("v-setup", "نقشهٔ این مثال یک زنجیرهٔ یک‌بعدی از یازده گره است. آرایهٔ node_v مختصات ثابت نقشه را از صفر تا ده نگه می‌دارد. پیش‌نمونه‌های اولیه در آرایهٔ M0_v قرار دارند و یک پاره‌خط افقی در ارتفاع y = 0.5 می‌سازند که از x = -0.5 تا x = 0.5 امتداد دارد. این تصویر تفاوت دو نقش را خوب نشان می‌دهد: node_v ترتیب و همسایگی زنجیره را روی نقشه تعیین می‌کند و ثابت است؛ ولی M0_v جایگاه پیش‌نمونه‌ها در فضای ویژگی است که می‌تواند خم شود و حرکت کند."),
        ("v-step", "اینجا یک به‌روزرسانی واقعی از آموزش را می‌بینیم. یک مشاهدهٔ تصادفی x انتخاب می‌شود. نزدیک‌ترین گره در فضای ویژگی برنده می‌شود. با شعاع r در این لحظه، برنده و گره‌های زنجیره که فاصلهٔ نقشه‌ای‌شان کمتر یا مساوی r است انتخاب می‌شوند. هر گرهٔ انتخاب‌شده به اندازهٔ اپسیلون ضربدر اختلاف خودش با x به سمت x حرکت می‌کند. در این گام ابتدایی برنده بیشترین حرکت را دارد و گره‌های بیرون شعاع دست‌نخورده می‌مانند."),
        ("v-training", "تکرار این به‌روزرسانی‌های کوچک، زنجیره را کم‌کم به سمت داده خم می‌کند. به‌روزرسانی‌های گستردهٔ اولیه زنجیره را به دو شاخه باز می‌کنند. با کوچک شدن شعاع، هر شاخه روی یکی از بازوهای V قرار می‌گیرد. گره‌هایی که روی زنجیره همسایه‌اند، به‌خاطر همکاری همسایگی معمولاً در فضای ویژگی هم نزدیک می‌مانند؛ ولی این یک گرایش است که الگوریتم ایجاد می‌کند، نه یک تضمین ریاضی."),
        ("v-result", "سه تصویر، زنجیرهٔ اولیه، وضعیت بعد از بیست دوره و زنجیرهٔ نهایی را مقایسه می‌کنند. نتیجه شکل V را با دقت دنبال می‌کند و ترتیب یازده گره را حفظ کرده است. زنجیره کشیده می‌شود تا دو بازو را بپوشاند و نزدیک رأس به‌شدت خم می‌شود. این نقشه هنوز یک زنجیرهٔ یک‌بعدی است: ترتیب آن ثابت است، ولی شکل آن در فضای ویژگی در طول آموزش یاد گرفته شده است."),
        ("v-compare", "در پایان یک مقایسهٔ کوتاه می‌بینیم. همان داده و همان الگوریتم را دوباره اجرا می‌کنیم، ولی این بار مشاهده‌ها با ترتیب تصادفی دیگری بازدید می‌شوند. زنجیره باز هم V را دنبال می‌کند و ترتیب گره‌ها را نگه می‌دارد، اما نزدیک رأس به‌طور محسوس پیچ می‌خورد و یک تاخوردگی کوچک در آن دیده می‌شود. این تغییر الگوریتم نیست؛ همان SOM است که مسیر تصادفی متفاوتی را طی کرده است. این مقایسه یادآوری می‌کند که SOM حفظ همسایگی را تشویق می‌کند، ولی نقشهٔ بدون اعوجاج را تضمین نمی‌کند."),
    ],
    "scenes": [
        {
            "id": "title", "start": 0, "end": 7,
            "slide": ["Self-Organizing Maps", "Model, BMU, neighbourhood update, and the V-shaped example"],
            "cues": [
                (0.5, 3.4, "نقشهٔ خودسازمانده داده‌ها را روی یک شبکهٔ ثابت و کم‌بعد سازمان می‌دهد."),
                (3.6, 6.8, "در این ویدیو مدل SOM را می‌سازیم و زنجیره‌ای یک‌بعدی را روی دادهٔ V‌شکل می‌بینیم."),
            ],
        },
        {
            "id": "intro", "start": 7, "end": 29,
            "slide": ["What is a Self-Organizing Map?", "Unsupervised learning · Kohonen, early 1980s · neighbourhood-preserving organization"],
            "cues": [
                (7.4, 12.0, "SOM یک روش یادگیری بدون‌نظارت است؛ داده‌ها برچسب یا خروجی هدف ندارند."),
                (12.2, 17.4, "تیوو کوهونن آن را در اوایل دههٔ ۱۹۸۰ معرفی کرد."),
                (17.6, 23.2, "هدف، سازمان‌دهی مشاهده‌های چندبعدی با حفظ رابطهٔ همسایگی است."),
                (23.4, 28.6, "تحلیل اکتشافی داده‌ها، سازمان‌دهی الگوها و مصورسازی از کاربردهای آن است."),
            ],
        },
        {
            "id": "model", "start": 29, "end": 55,
            "slide": ["Two spaces: map and feature", "Map coordinates are fixed · prototype vectors live in feature space"],
            "cues": [
                (29.4, 34.0, "دو فضا داریم: فضای نقشه که شبکهٔ ثابت خانه‌هاست، و فضای ویژگی که داده‌ها در آن‌اند."),
                (34.2, 39.4, "هر خانهٔ شبکه یک بردار پیش‌نمونه در فضای ویژگی دارد."),
                (39.6, 45.2, "مختصات خانه‌ها روی نقشه هرگز تغییر نمی‌کند؛ فقط بردارهای پیش‌نمونه جابه‌جا می‌شوند."),
                (45.4, 50.0, "همسایگی روی شبکه تعریف می‌شود، نه در فضای داده."),
                (50.2, 54.6, "شبکه می‌تواند کشیده یا خم شود؛ حفظ کامل توپولوژی تضمین نشده است."),
            ],
        },
        {
            "id": "bmu", "start": 55, "end": 77,
            "slide": ["The Best-Matching Unit (BMU)", "The prototype closest to the observation in feature space"],
            "cues": [
                (55.4, 60.0, "برای مشاهدهٔ x فاصلهٔ آن را تا همهٔ پیش‌نمونه‌ها در فضای ویژگی حساب می‌کنیم."),
                (60.2, 65.6, "پیش‌نمونه‌ای که کمترین فاصله را دارد برنده می‌شود؛ به خانهٔ آن BMU می‌گوییم."),
                (65.8, 71.0, "در رابطهٔ روی تصویر، j* شاخص پیش‌نمونهٔ برنده است."),
                (71.2, 76.6, "فاصله همیشه در فضای ویژگی سنجیده می‌شود، نه روی شبکهٔ نقشه."),
            ],
        },
        {
            "id": "update", "start": 77, "end": 111,
            "slide": ["Neighbourhood update", "The winner and its grid neighbours move toward x"],
            "cues": [
                (77.4, 82.6, "پس از یافتن برنده، همسایه‌های آن روی شبکه هم در یادگیری شرکت می‌کنند."),
                (82.8, 88.6, "اپسیلون نرخ یادگیری است و اندازهٔ گام حرکت را کنترل می‌کند."),
                (88.8, 94.6, "تابع h فاصلهٔ نقشه‌ای را به میزان تأثیر همسایگی تبدیل می‌کند."),
                (94.8, 100.6, "در همسایگی شعاعی، همهٔ گره‌های داخل شعاع r با ضریب یک حرکت می‌کنند."),
                (100.8, 106.2, "عبارت x منهای m_k جهت حرکت از جای فعلی به سمت مشاهده است."),
                (106.4, 110.6, "برنده و همسایه‌هایش به سمت x می‌روند و بقیه دست‌نخورده می‌مانند."),
            ],
        },
        {
            "id": "schedules", "start": 111, "end": 129,
            "slide": ["Learning rate and neighbourhood radius", "Broad cooperation first, local refinement later"],
            "cues": [
                (111.4, 116.4, "نرخ یادگیری اپسیلون به‌صورت خطی از یک به صفر کم می‌شود."),
                (116.6, 122.2, "شعاع همسایگی از R0 شروع می‌شود و تا پایان آموزش خطی کاهش می‌یابد."),
                (122.4, 128.6, "اول شعاع بزرگ نظم کلی می‌سازد؛ آخر شعاع کوچک تنظیم محلی را دقیق می‌کند."),
            ],
        },
        {
            "id": "v-data", "start": 129, "end": 153,
            "slide": ["The V-shaped data", "150 observations · upright V · apex at the bottom"],
            "cues": [
                (129.4, 134.6, "مثال اول: صد و پنجاه نقطه در اطراف دو بازوی یک V قائم تولید می‌کنیم."),
                (134.8, 140.0, "u ارتفاع روی بازو است و side بازوی چپ یا راست را انتخاب می‌کند."),
                (140.2, 145.4, "نویز گاوسی کوچک دو بازو را پهن‌تر می‌کند."),
                (145.6, 152.4, "رأس پایین است و بازوها به بالا باز می‌شوند؛ الگوریتم هیچ برچسبی از بازوها ندارد."),
            ],
        },
        {
            "id": "v-setup", "start": 153, "end": 177,
            "slide": ["Map space vs feature space", "11-node 1-D chain · horizontal initial prototypes at x₂ = 0.5"],
            "cues": [
                (153.4, 158.8, "نقشه یک زنجیرهٔ یک‌بعدی از 11 گره است؛ node_v مختصات ثابت 0 تا 10 را دارد."),
                (159.0, 164.4, "node_v فقط ترتیب و همسایگی را روی نقشه تعیین می‌کند."),
                (164.6, 170.0, "M0_v یک زنجیرهٔ افقی در ارتفاع 0.5 در فضای ویژگی است."),
                (170.2, 176.6, "ترتیب زنجیره ثابت است، ولی جایگاه M0_v در فضای ویژگی خم می‌شود."),
            ],
        },
        {
            "id": "v-step", "start": 177, "end": 209,
            "slide": ["One online update on the V", "Sample x → BMU → move the winner and its map neighbours"],
            "cues": [
                (177.4, 182.8, "یک به‌روزرسانی واقعی از اجرای آموزش SOM را می‌بینیم."),
                (183.0, 188.4, "یک مشاهدهٔ تصادفی x انتخاب می‌شود و نزدیک‌ترین گره به آن برنده است."),
                (188.6, 194.4, "شعاع r مشخص می‌کند کدام گره‌های زنجیره همراه برنده به‌روز شوند."),
                (194.6, 200.8, "گره‌های داخل شعاع به اندازهٔ اپسیلون به سمت x جابه‌جا می‌شوند."),
                (201.0, 208.6, "برنده بیشترین حرکت را دارد و گره‌های بیرون شعاع دست‌نخورده می‌مانند."),
            ],
        },
        {
            "id": "v-training", "start": 209, "end": 249,
            "slide": ["Training the chain", "Local neighbourhood updates produce global organization"],
            "cues": [
                (209.4, 215.0, "تکرار این به‌روزرسانی‌های کوچک زنجیره را کم‌کم به سمت ابر داده خم می‌کند."),
                (215.2, 221.0, "به‌روزرسانی‌های گستردهٔ اولیه زنجیره را به دو شاخه باز می‌کنند."),
                (221.2, 227.0, "با کوچک شدن شعاع، هر شاخه روی یک بازوی V قرار می‌گیرد."),
                (227.2, 233.6, "گره‌های همسایه در زنجیره معمولاً در فضای ویژگی هم نزدیک می‌مانند."),
                (233.8, 239.6, "این نظم از همکاری همسایه‌ها می‌آید، نه از دانستن شکل داده."),
                (239.8, 248.4, "در مراحل آخر، شعاع کوچک فقط تنظیم‌های محلی و ظریف را انجام می‌دهد."),
            ],
        },
        {
            "id": "v-result", "start": 249, "end": 273,
            "slide": ["Result: initial · middle · final", "Order is kept; the 11-node chain bends into the V"],
            "cues": [
                (249.4, 254.8, "سه تصویر زنجیرهٔ اولیه، میانی و نهایی را از اجرای واقعی مقایسه می‌کنند."),
                (255.0, 260.6, "زنجیره شکل V را دنبال می‌کند و ترتیب گره‌ها حفظ شده است."),
                (260.8, 266.4, "در این اجرا زنجیره تمیز و بدون پیچ اضافی روی دو بازو می‌نشیند."),
                (266.6, 272.6, "اما SOM توپولوژی را تشویق می‌کند؛ حفظ بدون اعوجاج تضمین نمی‌شود."),
            ],
        },
        {
            "id": "v-compare", "start": 273, "end": 289,
            "slide": ["Another run: a different random visit order", "Same data and algorithm · the chain can twist near the vertex"],
            "cues": [
                (273.4, 279.0, "اجرای دیگری با همان داده و الگوریتم، اما با ترتیب تصادفی متفاوت نمونه‌ها."),
                (279.2, 285.0, "نزدیک رأس V، زنجیره به‌صورت محسوس پیچ می‌خورد و تاخوردگی دیده می‌شود."),
                (285.2, 288.6, "ترتیب گره‌ها همان است؛ فقط جایگاه آن‌ها در فضای ویژگی تغییر کرده است."),
            ],
        },
    ],
}
