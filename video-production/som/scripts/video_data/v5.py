VIDEO = {
    "key": "video5",
    "comp": "SomColour",
    "filename": "05-som-colour-organization",
    "title_en": "Colour Organization with a Two-Dimensional SOM",
    "title_fa": "سازمان‌دهی رنگ‌ها با SOM دوبعدی",
    "thumb_time": 143,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb",
    "tags": ["Self-Organizing Map", "RGB colours", "colour organization", "12x12 map",
             "12×12 SOM", "NumPy reshape", "unsupervised learning", "MFDS",
             "نقشه خودسازمانده", "سازمان‌دهی رنگ", "فضای RGB"],
    "objectives": [
        "Represent an RGB colour as a point in [0,1]³.",
        "Explain how a 2-D SOM organizes 3-D colour samples.",
        "Explain that similar colours tend to become neighbours without a prescribed order.",
        "Explain that a 2-D map cannot preserve all distances of the 3-D RGB cube.",
        "Read the concise Python code that generates and displays the colour map.",
    ],
    "description_en": (
        "A silent instructional video (English on-screen content, Persian subtitles) that applies a 12×12 "
        "Self-Organizing Map to 500 RGB colour samples from the MFDS notebook. It explains RGB vectors in three "
        "dimensions, the random initial colour map, the hard-radius neighbourhood learning, the final learned "
        "colour organization, and a concise Python walkthrough including C.reshape(12, 12, 3) with nearest-neighbour "
        "display.\n\n"
        "Course page: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "Notebook: https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb\n"
        "Source and licence: MFDS course materials, Computer Science Department, Ferdowsi University of Mashhad "
        "(CC0 per repository notice)."
    ),
    "description_fa": (
        "ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که یک SOM دوبعدی ۱۲ در ۱۲ را روی ۵۰۰ نمونهٔ "
        "رنگ RGB از دفترچهٔ MFDS آموزش می‌دهد: بردارهای RGB در فضای سه‌بعدی، نقشهٔ اولیهٔ تصادفی، یادگیری با همسایگی "
        "شعاعی، سازمان‌دهی نهایی رنگ‌ها و مرور کوتاه کد پایتون شامل C.reshape(12, 12, 3) و نمایش بدون درهم‌آمیزی.\n\n"
        "صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "مخزن درس: https://github.com/fum-cs/mfds\n"
        "منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد (CC0 طبق اعلام مخزن)."
    ),
    "attribution": (
        "Course material: MFDS, Department of Computer Science, Ferdowsi University of Mashhad; instructor "
        "Mahmood Amintoosi. Colour experiment follows notebook cells som-cintro-01, som-colcode-1 and "
        "som-cdisc-001. Repository notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "Our last example changes the feature space, not the algorithm. Each observation is an RGB colour with three numbers, while the map is still a two-dimensional grid. The goal is to see how neighbourhood organization behaves when the data live in three dimensions."),
        ("rgb", "A colour is written as x equals R, G, B, with each component between zero and one. So the feature space is a unit cube. In the notebook, five hundred samples are drawn uniformly from that cube with seed four. The map is twelve by twelve, giving one hundred forty-four prototypes, and each prototype is also an RGB vector. There are no colour names and no desired arrangement."),
        ("initial", "Here is the initial map, C-zero. Every cell shows the RGB vector of its prototype as a colour. Because the prototypes start at random, neighbouring cells have unrelated colours and the grid looks noisy. The scatter on the right shows the same one hundred forty-four prototypes inside the RGB cube. The algorithm receives only distances in this cube."),
        ("learning", "Training uses the same hard-radius online function as in the V example, with one difference: now each feature vector has three components instead of two. For a sampled colour x, the BMU is the closest prototype in RGB space. Then every cell inside radius r moves toward x with learning rate epsilon. The left grid shows the actual state before and after real updates, while epsilon and r decrease from one and six cells to nearly zero."),
        ("evolution", "Watch the whole run. Early on, with a large radius, large groups of cells change together and broad colour regions begin to form. As the radius shrinks, the boundaries become smoother and finer. Similar colours gradually sit in neighbouring cells, without anyone telling the map which colours belong together. This order comes from RGB distances and the map neighbourhood together."),
        ("final", "This is the final map, reshaped from one hundred forty-four RGB vectors into twelve by twelve cells. Each square is exactly the prototype vector stored in the Python result, and the displayed sample cells show those real numeric values. Notice that some colours are repeated or similar: a two-dimensional sheet cannot preserve all distances of the three-dimensional RGB cube exactly. The map is an organized display, not a lossless copy of the cube."),
        ("python", "The concise code follows the same function. Q equals twelve defines the map size. A seeded generator produces the five hundred colours and the random initial prototypes. The call to som trains the map with thirty epochs and initial radius six. Finally, reshape turns the one hundred forty-four weight rows into a twelve by twelve by three image array, and imshow with nearest interpolation shows the exact colour of each cell without blending."),
        ("wrap", "So the colour experiment shows the same SOM mechanism in a three-dimensional feature space. The grid is two-dimensional, prototype vectors are three-dimensional, and neighbourhood cooperation produces a readable colour organization with inevitable distortion."),
    ],
    "narration_fa": [
        ("title", "آخرین مثال ما فضای ویژگی را عوض می‌کند، نه الگوریتم را. هر مشاهده یک رنگ RGB با سه عدد است، ولی نقشه همچنان یک شبکهٔ دوبعدی است. هدف این است که ببینیم سازمان‌دهی همسایگی در فضای سه‌بعدی چگونه رفتار می‌کند."),
        ("rgb", "هر رنگ به‌صورت x برابر R، G، B نوشته می‌شود که هر مؤلفه بین صفر و یک است. پس فضای ویژگی یک مکعب واحد است. در دفترچه، پانصد نمونه به‌صورت یکنواخت از این مکعب با بذر چهار برداشته می‌شود. نقشه دوازده در دوازده است، یعنی صد و چهل و چهار پیش‌نمونه، و هر پیش‌نمونه خودش یک بردار RGB است. هیچ نام رنگ و چیدمان مطلوبی داده نمی‌شود."),
        ("initial", "این نقشهٔ اولیه C-صفر است. هر خانه رنگ بردار پیش‌نمونهٔ خودش را نشان می‌دهد. چون پیش‌نمونه‌ها تصادفی شروع می‌شوند، رنگ خانه‌های مجاور بی‌ربط است و شبکه شلوغ به نظر می‌رسد. پراکنش سمت راست همان صد و چهل و چهار پیش‌نمونه را در مکعب RGB نشان می‌دهد. الگوریتم فقط فاصله‌ها را در همین مکعب می‌بیند."),
        ("learning", "آموزش از همان تابع برخط شعاعی سخت مثال V استفاده می‌کند، با یک تفاوت: حالا هر بردار ویژگی سه مؤلفه دارد نه دو. برای رنگ نمونه‌گیری‌شدهٔ x، BMU نزدیک‌ترین پیش‌نمونه در فضای RGB است. سپس هر خانهٔ داخل شعاع r با نرخ یادگیری اپسیلون به سمت x می‌رود. شبکهٔ سمت چپ وضعیت واقعی قبل و بعد از به‌روزرسانی‌ها را نشان می‌دهد و اپسیلون و r از یک و شش خانه به نزدیک صفر کم می‌شوند."),
        ("evolution", "کل اجرا را ببینید. اول که شعاع بزرگ است، گروه‌های بزرگی از خانه‌ها با هم تغییر می‌کنند و نواحی رنگی درشت شکل می‌گیرند. با کوچک شدن شعاع، مرزها نرم‌تر و دقیق‌تر می‌شوند. رنگ‌های مشابه کم‌کم در خانه‌های مجاور می‌نشینند، بدون اینکه کسی به نقشه بگوید کدام رنگ‌ها به هم تعلق دارند. این نظم از فاصله‌های RGB و همسایگی نقشه با هم می‌آید."),
        ("final", "این نقشهٔ نهایی است که از صد و چهل و چهار بردار RGB به دوازده در دوازده خانه تبدیل شده. هر مربع دقیقاً بردار پیش‌نمونهٔ ذخیره‌شده در خروجی پایتون است و خانه‌های نمونهٔ نشان‌داده‌شده همان مقادیر عددی واقعی را دارند. ببینید برخی رنگ‌ها تکراری یا شبیه‌اند: یک صفحهٔ دوبعدی نمی‌تواند همهٔ فاصله‌های مکعب سه‌بعدی RGB را دقیق حفظ کند. نقشه یک نمایش سازمان‌یافته است، نه کپی بی‌اتلاف مکعب."),
        ("python", "کد کوتاه از همان تابع استفاده می‌کند. Q برابر دوازده اندازهٔ نقشه را تعیین می‌کند. یک مولد بذر‌دار پانصد رنگ و پیش‌نمونه‌های اولیهٔ تصادفی را می‌سازد. فراخوانی som نقشه را با سی دوره و شعاع اولیهٔ شش آموزش می‌دهد. در پایان، reshape صد و چهل و چهار سطر وزن را به آرایهٔ تصویر دوازده در دوازده در سه تبدیل می‌کند و imshow با درون‌یابی nearest رنگ دقیق هر خانه را بدون درهم‌آمیزی نشان می‌دهد."),
        ("wrap", "پس آزمایش رنگ همان سازوکار SOM را در فضای ویژگی سه‌بعدی نشان می‌دهد. شبکه دوبعدی، بردارهای پیش‌نمونه سه‌بعدی، و همکاری همسایگی سازمان‌دهی خوانای رنگ را با اعوجاج ناگزیر می‌سازد."),
    ],
    "scenes": [
        {
            "id": "title", "start": 0, "end": 7,
            "slide": ["Colour Organization with a Two-Dimensional SOM", "A 12×12 map of 144 RGB prototypes over 500 random RGB samples"],
            "cues": [
                (0.5, 3.4, "در این ویدیو یک SOM دوبعدی دوازده در دوازده را روی نمونه‌های رنگ RGB آموزش می‌دهیم."),
                (3.6, 6.8, "ورودی سه‌بعدی است، ولی نقشه دوبعدی است."),
            ],
        },
        {
            "id": "rgb", "start": 7, "end": 35,
            "slide": ["RGB data in 3-D feature space", "500 samples · x = (R, G, B) in [0,1]³ · map is a 2-D 12×12 grid"],
            "cues": [
                (7.4, 13.4, "هر نمونه یک رنگ است و با سه عدد بین صفر و یک نمایش داده می‌شود: قرمز، سبز، آبی."),
                (13.6, 19.4, "پس فضای ویژگی مکعب یکه است و هر رنگ یک نقطه در آن است."),
                (19.6, 25.4, "در درس پانصد نمونهٔ تصادفی RGB با بذر چهار تولید می‌شود."),
                (25.6, 34.4, "نقشه دوازده در دوازده است: صد و چهل و چهار پیش‌نمونه که هر کدام یک بردار RGB سه‌بعدی است."),
            ],
        },
        {
            "id": "initial", "start": 35, "end": 57,
            "slide": ["Initial map: random colours", "Each cell holds one RGB prototype · initially no order"],
            "cues": [
                (35.4, 41.0, "در ابتدا رنگ صد و چهل و چهار خانه کاملاً تصادفی است و هیچ نظمی ندارند."),
                (41.2, 46.8, "رنگ خانه‌های مجاور لزوماً شبیه هم نیست."),
                (47.0, 52.4, "الگوریتم هیچ نام رنگ یا ترتیب ازپیش‌تعیین‌شده‌ای دریافت نمی‌کند."),
                (52.6, 56.4, "نقشه باید نظم را از فاصله‌های RGB یاد بگیرد."),
            ],
        },
        {
            "id": "learning", "start": 57, "end": 87,
            "slide": ["Learning on the colour map", "Hard-radius online update · winner and map neighbours move toward the sampled colour"],
            "cues": [
                (57.4, 63.4, "در هر گام یک رنگ تصادفی x انتخاب می‌شود و نزدیک‌ترین پیش‌نمونه در فضای RGB برنده می‌شود."),
                (63.6, 69.6, "سپس برنده و خانه‌های داخل شعاع همسایگی به سمت آن رنگ حرکت می‌کنند."),
                (69.8, 75.4, "اول که شعاع و نرخ یادگیری بزرگ‌اند، گروه‌های بزرگ خانه‌ها با هم تغییر می‌کنند."),
                (75.6, 81.4, "با کاهش آن‌ها، تغییرات محلی‌تر و ظریف‌تر می‌شوند."),
                (81.6, 86.4, "رنگ هر خانه عدد RGB بردار وزن همان خانه است؛ رنگ دستی ساخته نمی‌شود."),
            ],
        },
        {
            "id": "evolution", "start": 87, "end": 121,
            "slide": ["Training evolution", "From random colours to smooth neighbouring colour regions"],
            "cues": [
                (87.4, 93.4, "کل آموزش را ببینید؛ رنگ‌ها کم‌کم روی شبکه مرتب می‌شوند."),
                (93.6, 99.6, "در مراحل اول نواحی رنگی درشت شکل می‌گیرند."),
                (99.8, 105.8, "با کوچک شدن شعاع، مرزهای رنگی نرم‌تر و منظم‌تر می‌شوند."),
                (106.0, 112.2, "رنگ‌های مشابه آرام‌آرام در خانه‌های مجاور قرار می‌گیرند."),
                (112.4, 120.4, "این نظم از فاصله‌های RGB و به‌روزرسانی همسایگی پدید می‌آید، بدون ترتیب ازپیش‌تعیین‌شده."),
            ],
        },
        {
            "id": "final", "start": 121, "end": 151,
            "slide": ["Final map = actual Python output", "Cell colour = prototype RGB vector of C.reshape(12, 12, 3)"],
            "cues": [
                (121.4, 127.4, "این نقشهٔ نهایی، خروجی واقعی کد پایتون است."),
                (127.6, 133.6, "رنگ هر خانه برابر بردار RGB پیش‌نمونهٔ همان خانه است؛ هیچ رنگی تقریبی نیست."),
                (133.8, 139.6, "جدول چند خانه، مقادیر واقعی RGB را نشان می‌دهد."),
                (139.8, 145.0, "در نقشهٔ نهایی، رنگ‌های مشابه در نواحی کنار هم قرار دارند."),
                (145.2, 150.4, "ولی نقشهٔ دوبعدی نمی‌تواند همهٔ فاصله‌های مکعب سه‌بعدی RGB را دقیق حفظ کند."),
            ],
        },
        {
            "id": "python", "start": 151, "end": 187,
            "slide": ["Concise Python walkthrough", "Same som() · Q=12 · 500 RGB samples · C.reshape(12, 12, 3)"],
            "cues": [
                (151.4, 157.4, "Q برابر دوازده اندازهٔ نقشه را تعیین می‌کند."),
                (157.6, 163.6, "مولد با بذر چهار پانصد رنگ و پیش‌نمونه‌های اولیهٔ تصادفی را می‌سازد."),
                (163.8, 169.8, "فراخوانی som نقشه را با سی دوره و شعاع اولیهٔ شش آموزش می‌دهد."),
                (170.0, 176.2, "reshape صد و چهل و چهار سطر وزن را به آرایهٔ دوازده در دوازده در سه تبدیل می‌کند."),
                (176.4, 182.4, "imshow با درون‌یابی nearest رنگ دقیق هر خانه را بدون درهم‌آمیزی نشان می‌دهد."),
                (182.6, 186.4, "پس تصویر نهایی خروجی واقعی مدل SOM است."),
            ],
        },
        {
            "id": "wrap", "start": 187, "end": 199,
            "slide": ["Summary", "Two-dimensional grid · three-dimensional feature space · neighbourhood organization"],
            "cues": [
                (187.4, 191.2, "این مثال همان سازوکار SOM را در فضای ویژگی سه‌بعدی نشان داد."),
                (191.4, 195.4, "شبکه دوبعدی است و پیش‌نمونه‌ها سه‌بعدی‌اند."),
                (195.6, 198.8, "همکاری همسایگی سازمان‌دهی خوانای رنگ‌ها را می‌سازد، با اعوجاج ناگزیر."),
            ],
        },
    ],
}
