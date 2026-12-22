VIDEO = {
    "key": "video2",
    "comp": "SomPythonV",
    "filename": "02-som-python-v-example",
    "title_en": "Python Implementation of the V-Shaped SOM",
    "title_fa": "پیاده‌سازی پایتون SOM برای دادهٔ V‌شکل",
    "thumb_time": 198,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb",
    "tags": ["SOM Python", "NumPy", "Self-Organizing Map implementation", "online learning",
             "hard-radius neighbourhood", "BMU argmin", "V-shaped data", "MFDS",
             "پیاده‌سازی پایتون", "نقشه خودسازمانده", "کد نومپی"],
    "objectives": [
        "Read the V-shaped data-generation code and its random seed.",
        "Distinguish node_v (fixed map coordinates) from M0_v (initial prototypes).",
        "Connect the BMU equation to the argmin code line.",
        "Explain the learning-rate and radius schedules with exact denominators.",
        "Explain how the neighbourhood mask and the indexed update work.",
    ],
    "description_en": (
        "A silent instructional video (English on-screen content, Persian subtitles) that walks through the Python "
        "implementation of the one-dimensional SOM on the V-shaped dataset from the MFDS notebook. It covers data "
        "generation with seed 2, the horizontal initial chain, training with seed 3, BMU selection, the linear "
        "learning-rate and radius schedules, the hard-radius neighbourhood mask, and the indexed NumPy update.\n\n"
        "Course page: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "Notebook: https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb\n"
        "Source and licence: MFDS course materials, Computer Science Department, Ferdowsi University of Mashhad "
        "(CC0 per repository notice)."
    ),
    "description_fa": (
        "ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که پیاده‌سازی پایتون SOM یک‌بعدی را روی دادهٔ "
        "V‌شکل درس MFDS خط‌به‌خط توضیح می‌دهد: تولید داده با بذر ۲، زنجیرهٔ افقی اولیه، آموزش با بذر ۳، انتخاب BMU، "
        "برنامهٔ کاهش نرخ یادگیری و شعاع، ماسک همسایگی شعاعی و به‌روزرسانی نمایه‌ای در NumPy.\n\n"
        "صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "مخزن درس: https://github.com/fum-cs/mfds\n"
        "منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد (CC0 طبق اعلام مخزن)."
    ),
    "attribution": (
        "Course material: MFDS, Department of Computer Science, Ferdowsi University of Mashhad; instructor "
        "Mahmood Amintoosi. Code shown matches the course notebook cells f93d7256, 432c9020 and som-v-run-code. "
        "Repository notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "Now we take the equations apart and match each one to a line of Python. We will use the one-dimensional chain and the V-shaped data from the course notebook, so every number on screen comes from the exact code."),
        ("setup", "First we generate the data. A seeded generator with seed two produces u, side, and the Gaussian noise. Then X-v stacks side times u and u. The next lines define twenty map nodes and twenty initial weights. The map coordinates are integer pairs along a line, while the weights are a horizontal segment in feature space. The horizontal chain and the notebook's seed three are both intentional choices from the course."),
        ("initial", "It is easy to mix up node-v and M-zero-v. node-v stores the fixed map coordinates and never changes. M-zero-v stores the initial prototypes in feature space. The training function updates a copy of M, so the original array stays available for comparison. In the feature-space plot, the green dots are the data and the orange points are the horizontal initial chain."),
        ("function", "The function accepts X, M, epochs, R-zero, seed, node, and an optional snapshots dictionary. It computes total as epochs times the number of observations, which here is forty times one hundred fifty, or six thousand updates. Two nested loops walk through the epochs and through the samples in each epoch."),
        ("bmu", "Inside the loop, one random observation is drawn. Then NumPy subtracts x from every row of M, squares it, sums across the two features, and picks the smallest value with argmin. That single line is exactly j-star equals arg-min of the squared Euclidean distance. The winner index j is the row of the closest prototype."),
        ("schedules_mask", "Next come the schedules. Epsilon is one minus t over total. The radius is R-zero times one minus t over total minus one. The denominator total minus one makes the radius reach zero exactly on the last update. The mask compares squared map distances to the BMU with r squared, so every node within map distance r is True. On a chain, that is the interval of nodes around the winner."),
        ("update", "Only the True rows are changed. The indexed line adds epsilon times x minus the old weight to each selected row, which is exactly the hard-radius update equation. Nodes outside the mask keep their weights. Then t increases by one and the next random sample follows. Because radius and learning rate both fall, early updates move many nodes while late updates refine small local groups."),
        ("train_result", "After every epoch, the code can store a copy of the weights in the snapshots dictionary. The three panels show the initial chain, the state after epoch twenty, and the final chain, all from the verified run. The chain has bent into the V while keeping its node order, and the raw result still contains a short folded segment."),
        ("wrap", "So the mapping is simple. The BMU is argmin over squared distances, the neighbourhood is a mask on node distances, and the update is one indexed NumPy operation. Every mathematical symbol in the previous video appears in one executable line."),
    ],
    "narration_fa": [
        ("title", "حالا معادله‌ها را باز می‌کنیم و هر کدام را با یک خط پایتون تطبیق می‌دهیم. از زنجیرهٔ یک‌بعدی و دادهٔ V‌شکل دفترچهٔ درس استفاده می‌کنیم؛ پس همهٔ اعداد روی تصویر از همان کد واقعی می‌آیند."),
        ("setup", "اول داده را تولید می‌کنیم. یک مولد تصادفی با بذر دو مقادیر u و side و نویز گاوسی را می‌سازد. سپس X-v ستون side ضربدر u و ستون u را کنار هم می‌گذارد. خطوط بعد بیست گره نقشه و بیست وزن اولیه را تعریف می‌کنند. مختصات نقشه زوج‌های صحیح روی یک خط‌اند و وزن‌ها یک پاره‌خط افقی در فضای ویژگی‌اند. زنجیرهٔ افقی و بذر سه هر دو انتخاب آگاهانهٔ درس‌اند."),
        ("initial", "اشتباه رایج جابه‌جا گرفتن node-v و M-صفر-v است. node-v مختصات ثابت نقشه را نگه می‌دارد و هرگز عوض نمی‌شود. M-صفر-v پیش‌نمونه‌های اولیه در فضای ویژگی است. تابع آموزش روی یک کپی از M کار می‌کند تا آرایهٔ اصلی برای مقایسه بماند. در نمودار فضای ویژگی، نقطه‌های سبز داده و نقطه‌های نارنجی زنجیرهٔ افقی اولیه‌اند."),
        ("function", "تابع ورودی‌های X، M، epochs، R-صفر، seed، node و یک دیکشنری اختیاری snapshots را می‌گیرد. ابتدا total را برابر تعداد دوره‌ها ضربدر تعداد مشاهده‌ها حساب می‌کند؛ اینجا چهل ضربدر صد و پنجاه، یعنی شش هزار به‌روزرسانی. دو حلقهٔ تو‌در‌تو دوره‌ها و نمونه‌های هر دوره را طی می‌کنند."),
        ("bmu", "داخل حلقه یک مشاهدهٔ تصادفی انتخاب می‌شود. سپس NumPy مقدار x را از همهٔ سطرهای M کم می‌کند، مربع می‌کند، در دو ویژگی جمع می‌زند و با argmin کمترین را برمی‌دارد. همین یک خط دقیقاً رابطهٔ j ستاره برابر argmin فاصلهٔ مربعی اقلیدسی است. شاخص j سطر نزدیک‌ترین پیش‌نمونه است."),
        ("schedules_mask", "بعد نوبت برنامه‌های کاهش است. اپسیلون برابر یک منهای t تقسیم بر total است. شعاع برابر R-صفر ضربدر یک منهای t تقسیم بر total منهای یک است. مخرج total منهای یک باعث می‌شود شعاع دقیقاً در آخرین به‌روزرسانی صفر شود. ماسک فاصلهٔ مربعی گره‌ها تا برنده را با مربع r مقایسه می‌کند؛ پس هر گره با فاصلهٔ نقشه‌ای کمتر یا مساوی r مقدار True می‌گیرد. روی زنجیره این یعنی یک بازهٔ پیوسته دور برنده."),
        ("update", "فقط سطرهای True تغییر می‌کنند. خط نمایه‌ای، اپسیلون ضربدر x منهای وزن قبلی را به هر سطر انتخاب‌شده اضافه می‌کند که دقیقاً معادلهٔ به‌روزرسانی شعاعی است. گره‌های بیرون ماسک وزن خود را نگه می‌دارند. بعد t یک واحد زیاد می‌شود و نمونهٔ تصادفی بعدی می‌آید. چون شعاع و نرخ یادگیری هر دو کم می‌شوند، اولیه‌ها گره‌های زیادی را حرکت می‌دهند و پایان‌ها گروه‌های کوچک محلی را دقیق می‌کنند."),
        ("train_result", "در پایان هر دوره، کد می‌تواند یک کپی از وزن‌ها را در snapshots ذخیره کند. سه تصویر زنجیرهٔ اولیه، وضعیت بعد از دورهٔ بیستم و زنجیرهٔ نهایی را از اجرای تأییدشده نشان می‌دهند. زنجیره با حفظ ترتیب گره‌ها به شکل V خم شده و نتیجهٔ خام هنوز یک بخش کوتاه تاخورده دارد."),
        ("wrap", "پس تناظر ساده است. BMU با argmin فاصله‌های مربعی، همسایگی با ماسک فاصلهٔ گره‌ها، و به‌روزرسانی با یک عملیات نمایه‌ای NumPy انجام می‌شود. هر نماد ریاضی ویدیوی قبل در یک خط اجرایی ظاهر می‌شود."),
    ],
    "scenes": [
        {
            "id": "title", "start": 0, "end": 7,
            "slide": ["Python Implementation of the V-Shaped SOM", "From the SOM update rule to the course som() function"],
            "cues": [
                (0.5, 3.6, "در این ویدیو کد پایتون SOM را با دادهٔ V‌شکل درس خط‌به‌خط بررسی می‌کنیم."),
                (3.8, 6.8, "هر خط کد را به معادلهٔ ریاضی همان عملیات وصل می‌کنیم."),
            ],
        },
        {
            "id": "setup", "start": 7, "end": 39,
            "slide": ["Data generation", "Seed 2 · upright V · horizontal initial chain"],
            "cues": [
                (7.4, 13.0, "داده با مولد تصادفی و بذر دو تولید می‌شود؛ پس اجرای کد تکرارپذیر است."),
                (13.2, 18.6, "u ارتفاع روی بازو است و side بازوی چپ یا راست را مشخص می‌کند."),
                (18.8, 24.0, "X-v از کنار هم گذاشتن side ضربدر u و u، به‌اضافهٔ نویز، ساخته می‌شود."),
                (24.2, 30.0, "بیست گره نقشه روی یک زنجیره و بیست وزن اولیه به‌صورت افقی تعریف می‌شوند."),
                (30.2, 38.4, "در آموزش از بذر سه استفاده می‌شود؛ این همان تنظیم دفترچهٔ درس است."),
            ],
        },
        {
            "id": "initial", "start": 39, "end": 65,
            "slide": ["Map coordinates and weights", "node_v is fixed · M0_v moves during training"],
            "cues": [
                (39.4, 45.0, "node-v مختصات ثابت نقشه را نگه می‌دارد و در طول آموزش تغییر نمی‌کند."),
                (45.2, 51.0, "M-صفر-v بردارهای پیش‌نمونهٔ اولیه در فضای ویژگی است."),
                (51.2, 57.0, "در نمودار، نقطه‌های سبز داده و نقطه‌های نارنجی زنجیرهٔ افقی اولیه‌اند."),
                (57.2, 64.4, "تابع آموزش روی کپی M کار می‌کند تا آرایهٔ اصلی دست‌نخورده بماند."),
            ],
        },
        {
            "id": "function", "start": 65, "end": 93,
            "slide": ["Function header and training loops", "total = epochs × len(X) = 40 × 150 = 6000 updates"],
            "cues": [
                (65.4, 71.4, "تابع som وزن‌ها، تعداد دوره‌ها، شعاع اولیه، بذر، مختصات نقشه و snapshots را می‌گیرد."),
                (71.6, 77.4, "خط M.copy باعث می‌شود وزن‌های اصلی دست‌نخورده بمانند."),
                (77.6, 83.4, "total برابر تعداد دوره‌ها ضربدر تعداد نمونه‌هاست: چهل ضربدر صد و پنجاه، یعنی شش هزار."),
                (83.6, 92.4, "دو حلقهٔ تو‌در‌تو داریم: حلقهٔ بیرونی برای دوره‌ها و حلقهٔ درونی برای نمونه‌ها."),
            ],
        },
        {
            "id": "bmu", "start": 93, "end": 119,
            "slide": ["Pick a sample, find the BMU", "distance² = (M − x)² summed over features · argmin selects the winner"],
            "cues": [
                (93.4, 99.0, "در هر تکرار یک نمونهٔ تصادفی x از داده‌ها انتخاب می‌شود."),
                (99.2, 105.4, "عبارت M منهای x مربع، اختلاف مربعی هر پیش‌نمونه تا x را می‌سازد."),
                (105.6, 111.4, "sum در محور یک، فاصلهٔ مربعی هر گره را به یک عدد تبدیل می‌کند."),
                (111.6, 118.4, "argmin شاخص j را برمی‌گرداند؛ همان j ستاره یا واحد برنده در فضای ویژگی."),
            ],
        },
        {
            "id": "schedules_mask", "start": 119, "end": 153,
            "slide": ["Schedules and the neighbourhood mask", "ε and r decrease linearly · mask = map distance squared ≤ r squared"],
            "cues": [
                (119.4, 125.0, "اپسیلون برابر یک منهای t تقسیم بر total است و خطی از یک به صفر می‌رسد."),
                (125.2, 131.4, "شعاع از R-صفر شروع می‌شود و مخرج آن total منهای یک است تا در پایان صفر شود."),
                (131.6, 138.0, "خط همسایگی، فاصلهٔ مربعی هر گره روی نقشه تا برنده را حساب می‌کند."),
                (138.2, 144.2, "گره‌هایی که فاصله‌شان کمتر یا مساوی r است True می‌شوند و به‌روزرسانی می‌شوند."),
                (144.4, 152.4, "چون r خطی کم می‌شود، در پایان فقط گره‌های بسیار نزدیک به برنده شریک می‌مانند."),
            ],
        },
        {
            "id": "update", "start": 153, "end": 181,
            "slide": ["Updating the selected weights", "M[neighbours] += eps * (x - M[neighbours]) · then t += 1"],
            "cues": [
                (153.4, 159.4, "خط به‌روزرسانی فقط سطرهایی را تغییر می‌دهد که همسایگی‌شان True شده است."),
                (159.6, 165.6, "اپسیلون ضربدر x منهای وزن قبلی، همان رابطهٔ w به‌علاوهٔ اپسیلون ضربدر x منهای w است."),
                (165.8, 172.0, "گره‌های بیرون ماسک وزن خود را نگه می‌دارند و حرکت نمی‌کنند."),
                (172.2, 180.6, "سپس t یک واحد زیاد می‌شود و نمونهٔ تصادفی بعدی وارد حلقه می‌شود."),
            ],
        },
        {
            "id": "train_result", "start": 181, "end": 205,
            "slide": ["Snapshots and the trained chain", "Initial · after epoch 20 · final · actual verified run"],
            "cues": [
                (181.4, 187.4, "در پایان هر دوره می‌توان یک کپی از وزن‌ها را در snapshots ذخیره کرد."),
                (187.6, 193.6, "زنجیره با حفظ ترتیب گره‌ها به شکل V خم شده است."),
                (193.8, 199.4, "نتیجهٔ خام هنوز یک بخش کوتاه تاخورده نزدیک رأس دارد."),
                (199.6, 204.4, "این خروجی واقعی الگوریتم است و دستی تغییر داده نشده است."),
            ],
        },
        {
            "id": "wrap", "start": 205, "end": 215,
            "slide": ["Equation ↔ code", "BMU → argmin · neighbourhood → node distance mask · update → M[neighbours]"],
            "cues": [
                (205.4, 210.4, "هر نماد معادلهٔ SOM یک خط مشخص در کد پایتون دارد."),
                (210.6, 214.6, "انتخاب برنده، همسایگی و به‌روزرسانی همین سه بخش کد هستند."),
            ],
        },
    ],
}
