VIDEO = {
    "key": "video2",
    "comp": "SomPythonV",
    "filename": "02-som-python-v-example",
    "narration_slug": "02-som-v-example-python",
    "title_en": "Python Implementation of the V-Shaped SOM",
    "title_fa": "پیاده‌سازی پایتون SOM برای دادهٔ V‌شکل",
    "thumb_time": 198,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb",
    "tags": ["SOM Python", "NumPy", "Self-Organizing Map implementation", "online learning",
             "hard-radius neighbourhood", "BMU argmin", "V-shaped data", "MFDS",
             "پیاده‌سازی پایتون", "نقشه خودسازمانده", "کد نومپی"],
    "objectives": [
        "Read the V-shaped data-generation code.",
        "Distinguish Xv, M0_v, and node_v: two roles in one feature space plus a fixed 1-D map.",
        "Connect the BMU equation to the argmin code line.",
        "Explain the learning-rate and radius schedules with exact denominators.",
        "Explain how the neighbourhood mask and the indexed update work.",
    ],
    "description_en": (
        "A silent instructional video (English on-screen content, Persian subtitles) that walks through the Python "
        "implementation of the one-dimensional SOM on the V-shaped dataset. It covers data generation, the "
        "horizontal initial chain of eleven prototypes at height 0.5, the distinction between Xv, M0_v, and "
        "node_v, BMU selection, the linear learning-rate and radius schedules, the hard-radius neighbourhood mask, "
        "and the indexed NumPy update.\n\n"
        "Course page: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "Notebook: https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb\n"
        "Source and licence: MFDS course materials, Computer Science Department, Ferdowsi University of Mashhad "
        "(CC0 per repository notice)."
    ),
    "description_fa": (
        "ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که پیاده‌سازی پایتون SOM یک‌بعدی را روی دادهٔ "
        "V‌شکل خط‌به‌خط توضیح می‌دهد: تولید داده، زنجیرهٔ افقی اولیه با یازده پیش‌نمونه در ارتفاع 0.5، تفاوت "
        "Xv و M0_v و node_v، انتخاب BMU، برنامهٔ کاهش نرخ یادگیری و شعاع، ماسک همسایگی شعاعی و به‌روزرسانی "
        "نمایه‌ای در NumPy.\n\n"
        "صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html\n"
        "مخزن درس: https://github.com/fum-cs/mfds\n"
        "منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد (CC0 طبق اعلام مخزن)."
    ),
    "attribution": (
        "Course material: MFDS, Department of Computer Science, Ferdowsi University of Mashhad; instructor "
        "Mahmood Amintoosi. Code shown matches the course notebook Self-Organizing-Maps.ipynb. "
        "Repository notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "In this video, we open the Python implementation of the one-dimensional SOM and connect each mathematical step to an executable line of code. The example uses one hundred fifty observations arranged around an upright V and a map made of eleven prototypes in a single chain."),
        ("setup", "First we create the data. One hundred fifty observations form an upright V: u is the height along an arm, side selects the left or right arm, and small Gaussian noise widens the two arms. The array Xv stores the resulting points. The next lines set n_nodes to eleven, build node_v as the fixed one-dimensional map coordinates, and build M0_v as eleven initial prototypes on a horizontal line at height zero point five. This height is easy to miss, so look at the plot: the initial chain lies at x-two equals zero point five, not on the horizontal axis."),
        ("initial", "Slide three makes a key distinction. Xv contains observed data points in the two-dimensional feature space. M0_v contains the initial prototype vectors in that same two-dimensional feature space. They are not two different spaces; they are two different objects drawn in one feature plot, with the green dots for Xv and the orange chain for M0_v. In contrast, node_v stores fixed one-dimensional map coordinates. It defines the order and the neighbourhood connections along the chain, and it never moves during training. M0_v is the array whose positions are updated."),
        ("function", "The function accepts X, M, epochs, R-zero, node, and an optional snapshots dictionary. It works on a copy of M, so the original array M0_v stays available for comparison. It computes total as epochs times the number of observations, which here is forty times one hundred fifty, or six thousand updates. Two nested loops walk through the epochs and through the samples in each epoch."),
        ("bmu", "Inside the loop, one random observation is drawn. Then NumPy subtracts x from every row of M, squares the result, sums across the two features, and picks the smallest value with argmin. That single line is exactly j-star equals arg-min of the squared Euclidean distance from x to the prototypes. The winner index j is the row of the closest prototype in feature space."),
        ("schedules_mask", "Next come the schedules. Epsilon is one minus t over total. The radius is R-zero times one minus t over total minus one. The denominator total minus one makes the radius reach zero exactly on the last update. The mask compares squared map distances to the BMU with r squared, so every node within map distance r gets True. On a chain, the selected nodes form one interval around the winner."),
        ("update", "Only the True rows are changed. The indexed line adds epsilon times x minus the old weight to each selected row, which is exactly the hard-radius update equation. Nodes outside the mask keep their weights. Then t increases by one and the next random sample follows. Because radius and learning rate both fall, early updates move many nodes while late updates refine small local groups."),
        ("train_result", "After every epoch, the code can store a copy of the weights in the snapshots dictionary. The three panels show the initial chain, the state after epoch twenty, and the final chain from the actual run. The chain has bent into the V while keeping its node order. With this run, the curve is clean and there is no extra twist near the vertex."),
        ("wrap", "So the mapping is simple. The BMU is argmin over squared distances, the neighbourhood is a mask on map distance between node_v entries, and the update is one indexed NumPy operation. Every mathematical symbol from the model appears in one executable line."),
    ],
    "narration_fa": [
        ("title", "در این ویدیو کد پایتون SOM یک‌بعدی را باز می‌کنیم و هر مرحلهٔ ریاضی را به یک خط اجرایی وصل می‌کنیم. مثال ما صد و پنجاه مشاهده در اطراف یک V قائم است و نقشهٔ آن از یازده پیش‌نمونه در یک زنجیرهٔ یک‌بعدی ساخته شده است."),
        ("setup", "اول داده را تولید می‌کنیم. صد و پنجاه مشاهده یک V قائم می‌سازند: u ارتفاع روی بازو است، side بازوی چپ یا راست را انتخاب می‌کند و نویز گاوسی کوچک دو بازو را پهن‌تر می‌کند. آرایهٔ Xv نقطه‌های حاصل را نگه می‌دارد. خطوط بعد n_nodes را 11 قرار می‌دهند، node_v را به‌عنوان مختصات ثابت نقشهٔ یک‌بعدی می‌سازند و M0_v را به‌صورت یازده پیش‌نمونهٔ اولیه روی یک خط افقی در ارتفاع 0.5 تعریف می‌کنند. دقت کنید که این ارتفاع را به‌راحتی می‌توان ندید: زنجیرهٔ اولیه در y = 0.5 قرار دارد، نه روی محور افقی y = 0."),
        ("initial", "اسلاید سوم یک تفاوت مهم را روشن می‌کند. Xv مشاهده‌های داده در فضای ویژگی دوبعدی است. M0_v پیش‌نمونه‌های اولیه در همان فضای ویژگی دوبعدی است. این دو دو فضای متفاوت نیستند؛ دو شیء متفاوت‌اند که در یک نمودار فضای ویژگی رسم می‌شوند: نقطه‌های سبز Xv و زنجیرهٔ نارنجی M0_v. در مقابل، node_v مختصات ثابت نقشهٔ یک‌بعدی را نگه می‌دارد. node_v ترتیب و همسایگی زنجیره را تعریف می‌کند و در طول آموزش هرگز تغییر نمی‌کند. M0_v آرایه‌ای است که جایگاه‌های آن به‌روزرسانی می‌شوند."),
        ("function", "تابع ورودی‌های X، M، epochs، R0، node و یک دیکشنری اختیاری snapshots را می‌گیرد. تابع روی یک کپی از M کار می‌کند تا آرایهٔ اصلی M0_v برای مقایسه دست‌نخورده بماند. ابتدا total را برابر تعداد دوره‌ها ضربدر تعداد مشاهده‌ها حساب می‌کند؛ اینجا 40 ضربدر 150، یعنی 6000 به‌روزرسانی. دو حلقهٔ تو‌در‌تو دوره‌ها و نمونه‌های هر دوره را طی می‌کنند."),
        ("bmu", "داخل حلقه یک مشاهدهٔ تصادفی x انتخاب می‌شود. سپس NumPy مقدار x را از همهٔ سطرهای M کم می‌کند، مربع می‌کند، در دو ویژگی جمع می‌زند و با argmin کمترین را برمی‌دارد. همین یک خط دقیقاً رابطهٔ j* = argmin ||x − m_k||² است. شاخص j سطر نزدیک‌ترین پیش‌نمونه در فضای ویژگی است."),
        ("schedules_mask", "بعد نوبت برنامه‌های کاهش است. مقدار eps برابر 1 منهای t تقسیم بر total است. شعاع r برابر R0 ضربدر 1 منهای t تقسیم بر total منهای 1 است. مخرج total منهای 1 باعث می‌شود شعاع دقیقاً در آخرین به‌روزرسانی صفر شود. ماسک، مجذور فاصلهٔ نقشه‌ای هر گره تا برنده را با مجذور r مقایسه می‌کند؛ پس هر گره با فاصلهٔ نقشه‌ای کمتر یا مساوی r مقدار True می‌گیرد. روی زنجیره، گره‌های انتخاب‌شده یک بازهٔ پیوسته دور برنده می‌سازند."),
        ("update", "فقط سطرهای True تغییر می‌کنند. خط نمایه‌ای، eps ضربدر اختلاف x و وزن قبلی را به هر سطر انتخاب‌شده اضافه می‌کند که دقیقاً معادلهٔ به‌روزرسانی شعاعی است. گره‌های بیرون ماسک وزن خود را نگه می‌دارند. بعد t یک واحد زیاد می‌شود و نمونهٔ تصادفی بعدی می‌آید. چون شعاع و نرخ یادگیری هر دو کم می‌شوند، به‌روزرسانی‌های اولیه گره‌های زیادی را جابه‌جا می‌کنند و به‌روزرسانی‌های پایانی گروه‌های کوچک محلی را دقیق می‌کنند."),
        ("train_result", "در پایان هر دوره، کد می‌تواند یک کپی از وزن‌ها را در snapshots ذخیره کند. سه تصویر زنجیرهٔ اولیه، وضعیت بعد از دورهٔ بیستم و زنجیرهٔ نهایی را از اجرای واقعی نشان می‌دهند. زنجیره با حفظ ترتیب گره‌ها به شکل V خم شده است. در این اجرا منحنی تمیز است و نزدیک رأس پیچ اضافی دیده نمی‌شود."),
        ("wrap", "پس تناظر ساده است. BMU با argmin فاصله‌های مربعی، همسایگی با ماسک فاصلهٔ نقشه‌ای بین درایه‌های node_v، و به‌روزرسانی با یک عملیات نمایه‌ای NumPy انجام می‌شود. هر نماد ریاضی مدل در یک خط اجرایی ظاهر می‌شود."),
    ],
    "scenes": [
        {
            "id": "title", "start": 0, "end": 7,
            "slide": ["Python Implementation of the V-Shaped SOM", "From the SOM update rule to the som() function"],
            "cues": [
                (0.5, 3.6, "در این ویدیو کد پایتون SOM را با دادهٔ V‌شکل خط‌به‌خط بررسی می‌کنیم."),
                (3.8, 6.8, "هر خط کد را به معادلهٔ ریاضی همان عملیات وصل می‌کنیم."),
            ],
        },
        {
            "id": "setup", "start": 7, "end": 39,
            "slide": ["Data generation", "150 observations · upright V · horizontal initial chain at x₂ = 0.5"],
            "cues": [
                (7.4, 13.0, "صد و پنجاه مشاهده در اطراف یک V قائم تولید می‌کنیم."),
                (13.2, 18.6, "u ارتفاع روی بازو است و side بازوی چپ یا راست را مشخص می‌کند."),
                (18.8, 24.0, "Xv از کنار هم گذاشتن side ضربدر u و u، به‌اضافهٔ نویز، ساخته می‌شود."),
                (24.2, 30.0, "n_nodes تعداد گره‌ها را 11 قرار می‌دهد؛ node_v ثابت و M0_v پیش‌نمونهٔ اولیه است."),
                (30.2, 38.4, "M0_v یک زنجیرهٔ افقی در ارتفاع 0.5 در فضای ویژگی است."),
            ],
        },
        {
            "id": "initial", "start": 39, "end": 65,
            "slide": ["The objects in the code: Xv, M0_v, node_v", "Two roles in one feature space · node_v is fixed 1-D map topology"],
            "cues": [
                (39.4, 45.0, "Xv مشاهده‌ها و M0_v پیش‌نمونه‌های اولیه‌اند؛ هر دو در یک فضای ویژگی دوبعدی."),
                (45.2, 51.0, "node_v مختصات ثابت نقشهٔ یک‌بعدی است و در طول آموزش تغییر نمی‌کند."),
                (51.2, 57.0, "node_v ترتیب و همسایگی زنجیره را تعیین می‌کند؛ M0_v در آموزش به‌روز می‌شود."),
                (57.2, 64.4, "پس node_v و M0_v دو نقش متفاوت دارند، نه دو فضای متفاوت."),
            ],
        },
        {
            "id": "function", "start": 65, "end": 93,
            "slide": ["Function header and training loops", "total = epochs × len(X) = 40 × 150 = 6000 updates"],
            "cues": [
                (65.4, 71.4, "تابع som وزن‌ها، دوره‌ها، شعاع اولیه، node_v و snapshots را می‌گیرد."),
                (71.6, 77.4, "کپی گرفتن از M باعث می‌شود وزن‌های اصلی دست‌نخورده بمانند."),
                (77.6, 83.4, "total برابر تعداد دوره‌ها ضربدر تعداد نمونه‌هاست: 40 ضربدر 150، یعنی 6000."),
                (83.6, 92.4, "دو حلقهٔ تو‌در‌تو داریم: حلقهٔ بیرونی برای دوره‌ها و حلقهٔ درونی برای نمونه‌ها."),
            ],
        },
        {
            "id": "bmu", "start": 93, "end": 119,
            "slide": ["Pick a sample, find the BMU", "distance² = (M − x)² summed over features · argmin selects the winner"],
            "cues": [
                (93.4, 99.0, "در هر تکرار یک نمونهٔ تصادفی x از داده‌ها انتخاب می‌شود."),
                (99.2, 105.4, "عبارت محاسبهٔ فاصله، اختلاف M و x را مربع می‌کند."),
                (105.6, 111.4, "sum در محور یک، فاصلهٔ مربعی هر گره را به یک عدد تبدیل می‌کند."),
                (111.6, 118.4, "argmin شاخص j را برمی‌گرداند؛ همان واحد برنده در فضای ویژگی."),
            ],
        },
        {
            "id": "schedules_mask", "start": 119, "end": 153,
            "slide": ["Schedules and the neighbourhood mask", "eps and r decrease linearly · mask = map distance squared ≤ r squared"],
            "cues": [
                (119.4, 125.0, "مقدار eps برابر 1 منهای t تقسیم بر total است و خطی از 1 به 0 می‌رسد."),
                (125.2, 131.4, "شعاع r از R0 شروع می‌شود و مخرج total منهای 1 است تا در پایان صفر شود."),
                (131.6, 138.0, "خط همسایگی، مجذور فاصلهٔ نقشه‌ای هر گره تا برنده را حساب می‌کند."),
                (138.2, 144.2, "گره‌هایی که فاصله‌شان کمتر یا مساوی r است True می‌شوند و به‌روزرسانی می‌شوند."),
                (144.4, 152.4, "چون r خطی کم می‌شود، در پایان فقط گره‌های بسیار نزدیک به برنده شریک می‌مانند."),
            ],
        },
        {
            "id": "update", "start": 153, "end": 181,
            "slide": ["Updating the selected weights", "M[neighbours] += eps * (x - M[neighbours]) · then t += 1"],
            "cues": [
                (153.4, 159.4, "خط به‌روزرسانی فقط سطرهایی را تغییر می‌دهد که همسایگی‌شان True شده است."),
                (159.6, 165.6, "eps ضربدر اختلاف x و وزن قبلی، همان رابطهٔ به‌روزرسانی روی تصویر است."),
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
                (193.8, 199.4, "در این اجرا زنجیره تمیز روی دو بازو می‌نشیند و پیچ اضافی ندارد."),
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
