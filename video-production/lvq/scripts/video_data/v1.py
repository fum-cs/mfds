VIDEO = {
    "key": "video1",
    "comp": "LvqFundamentals",
    "filename": "01-lvq-fundamentals",
    "narration_slug": "01-lvq-fundamentals",
    "title_en": "LVQ Fundamentals: Prototype-Based Classification",
    "title_fa": "مبانی LVQ: طبقه‌بندی مبتنی بر پیش‌نمونه",
    "thumb_time": 100,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.ipynb",
    "tags": ["Learning Vector Quantization", "LVQ", "supervised learning", "prototype",
             "nearest prototype", "Voronoi", "classification", "machine learning",
             "یادگیری بردار کوانتیزاسیون", "یادگیری با نظارت", "پیش‌نمونه"],
    "objectives": [
        "Explain what prototypes are and why they are useful.",
        "Describe nearest-prototype classification.",
        "Introduce Nearest Class Mean and its limitations.",
        "Explain Voronoi cells and decision boundaries.",
        "Write LVQ1 update rules and explain attract/repel.",
        "Describe training evolution and comparison with NCM and K-means.",
    ],
    "description_en": (
        "A silent instructional video (English on-screen content, Persian subtitles) that introduces "
        "Learning Vector Quantization as a supervised classification method. It explains prototypes, "
        "nearest-prototype classification, Nearest Class Mean, Voronoi decision boundaries, and the "
        "LVQ1 attract/repel update rules. It then shows a single update step, training evolution, "
        "and a comparison of NCM, K-means, and LVQ1 on a 3-class mixture problem.\n\n"
        "Course page: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.html\n"
        "Notebook: https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.ipynb\n"
        "Source and licence: MFDS course materials, Computer Science Department, Ferdowsi University of Mashhad."
    ),
    "description_fa": (
        "ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که یادگیری بردار کوانتیزاسیون "
        "را به‌عنوان یک روش طبقه‌بندی با نظارت معرفی می‌کند: پیش‌نمونه‌ها، طبقه‌بندی با نزدیک‌ترین "
        "پیش‌نمونه، میانگین کلاس، مرزهای Voronoi، و قواعد به‌روزرسانی جذب/دفع LVQ1. سپس یک گام "
        "به‌روزرسانی، تکامل آموزش، و مقایسهٔ NCM، K-means و LVQ1 روی مسئلهٔ مخلوط سه‌کلاسه نشان داده می‌شود.\n\n"
        "صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.html\n"
        "مخزن درس: https://github.com/fum-cs/mfds\n"
        "منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد."
    ),
    "attribution": (
        "Course material: MFDS (Mathematical Foundations of Data Science), Department of Computer Science, "
        "Ferdowsi University of Mashhad; instructor Mahmood Amintoosi. Notebook: Learning-Vector-Quantization.ipynb. "
        "Repository notice states CC0 licensing. Visuals and animations generated from the notebook's exact code."
    ),
    "narration_en": [
        ("title", "Learning Vector Quantization is a supervised classification method built on prototypes. In this first video we connect LVQ to the broader family of prototype-based methods: vector quantization, self-organizing maps, and nearest-centroid classification."),
        ("motivation", "The idea is simple: represent each class by a small set of labelled prototypes. A new observation is assigned the label of its nearest prototype. This compresses the training data into a few representative points and gives a fast, interpretable classifier."),
        ("npc-rule", "Given K times R labelled prototypes, each with a class label, a point x is classified by the label of the prototype closest to it in feature space. This is the nearest-prototype rule. It is the common core of NCM, K-means prototypes, and LVQ."),
        ("ncm", "Nearest Class Mean uses one prototype per class, placed at the class mean. It is transparent and easy to interpret, but one point per class can be too crude when a class is multimodal or has an irregular shape."),
        ("voronoi", "Each prototype owns a Voronoi cell: the set of points closer to it than to any other prototype. A class region is the union of the cells with that label. The boundary is piecewise linear and is determined entirely by prototype locations."),
        ("lvq-rules", "LVQ1 starts from labelled prototypes and updates them using the labels of individual observations. When the point and the nearest prototype share a class, the prototype moves toward the point. When they differ, it moves away. The learning rate decays to zero."),
        ("single-step", "Here is one real LVQ update. A training point x is drawn, its nearest prototype becomes the winner, and that prototype moves toward or away from x depending on whether the labels agree. Only the winner moves in LVQ1."),
        ("training", "Repeating this update moves prototypes away from decision boundaries and away from competing-class prototypes. The median distance to the nearest enemy prototype grows, which is the effect LVQ is designed to produce."),
        ("comparison", "On the 3-class mixture problem, NCM, K-means with five prototypes per class, and LVQ1 are compared by training and test error. LVQ is not guaranteed to improve every split; the test error is the honest check."),
        ("summary", "LVQ is supervised and label-aware. It builds on the prototype representation shared by VQ and SOM, but unlike SOM it uses no grid or neighbourhood cooperation, and unlike VQ it uses labels. K-means is a useful initialisation, not a required step."),
    ],
    "narration_fa": [
        ("title", "یادگیری بردار کوانتیزاسیون یک روش طبقه‌بندی با نظارت است که روی پیش‌نمونه‌ها بنا شده است. در این ویدیوی اول، LVQ را به خانوادهٔ بزرگ‌تر روش‌های مبتنی بر پیش‌نمونه وصل می‌کنیم: کوانتیزاسیون برداری، نقشهٔ خودسازمانده و طبقه‌بندی با نزدیک‌ترین میانگین."),
        ("motivation", "ایده ساده است: هر کلاس را با مجموعهٔ کوچکی از پیش‌نمونه‌های برچسب‌دار نمایش می‌دهیم. یک مشاهدهٔ جدید به کلاس نزدیک‌ترین پیش‌نمونهٔ خودش اختصاص می‌یابد. این کار دادهٔ آموزش را به چند نقطهٔ نماینده فشرده می‌کند و یک طبقه‌بند سریع و قابل فهم می‌سازد."),
        ("npc-rule", "با K ضربدر R پیش‌نمونهٔ برچسب‌دار، که هر کدام یک برچسب کلاس دارند، یک نقطهٔ x به برچسب نزدیک‌ترین پیش‌نمونه در فضای ویژگی طبقه‌بندی می‌شود. این قاعدهٔ نزدیک‌ترین پیش‌نمونه است و هستهٔ مشترک NCM، پیش‌نمونه‌های K-means و LVQ است."),
        ("ncm", "میانگین کلاس (NCM) از یک پیش‌نمونه به ازای هر کلاس استفاده می‌کند که در میانگین کلاس قرار می‌گیرد. این روش شفاف و قابل فهم است، اما یک نقطه به ازای هر کلاس وقتی کلاس چندوجهی یا شکل نامنظمی دارد بسیار ساده‌انگارانه است."),
        ("voronoi", "هر پیش‌نمونه یک سلول Voronoi دارد: مجموعهٔ نقاطی که به آن نزدیک‌ترند تا به هر پیش‌نمونهٔ دیگر. یک ناحیهٔ کلاس، اجتماع سلول‌هایی با آن برچسب است. مرز تکه‌ای خطی است و کاملاً با جایگاه پیش‌نمونه‌ها تعیین می‌شود."),
        ("lvq-rules", "LVQ1 از پیش‌نمونه‌های برچسب‌دار شروع می‌کند و آن‌ها را با استفاده از برچسب‌های مشاهده‌های منفرد به‌روز می‌کند. وقتی نقطه و نزدیک‌ترین پیش‌نمونه کلاس یکسانی دارند، پیش‌نمونه به سمت نقطه حرکت می‌کند. وقتی متفاوت‌اند، دور می‌شود. نرخ یادگیری به سمت صفر کاهش می‌یابد."),
        ("single-step", "اینجا یک به‌روزرسانی واقعی LVQ را می‌بینیم. یک نقطهٔ آموزشی x انتخاب می‌شود، نزدیک‌ترین پیش‌نمونه برنده می‌شود، و بسته به اینکه برچسب‌ها یکسان‌اند یا نه، آن پیش‌نمونه به سمت x حرکت یا از آن دور می‌شود. در LVQ1 فقط برنده حرکت می‌کند."),
        ("training", "تکرار این به‌روزرسانی پیش‌نمونه‌ها را از مرزهای تصمیم و از پیش‌نمونه‌های کلاس رقیب دور می‌کند. میانهٔ فاصلهٔ هر پیش‌نمونه تا نزدیک‌ترین پیش‌نمونهٔ دشمن رشد می‌کند که دقیقاً همان اثری است که LVQ برای آن طراحی شده است."),
        ("comparison", "روی مسئلهٔ مخلوط سه‌کلاسه، NCM، K-means با پنج پیش‌نمونه به ازای هر کلاس و LVQ1 بر اساس خطای آموزش و آزمون مقایسه می‌شوند. LVQ تضمین نمی‌کند که در هر تقسیم بهبود یابد؛ خطای آزمون معیار صادقانه است."),
        ("summary", "LVQ با نظارت است و به برچسب‌ها حساس است. آن روی نمایش پیش‌نمونهٔ مشترک VQ و SOM بنا شده، اما برخلاف SOM هیچ شبکه یا همکاری همسایگی استفاده نمی‌کند و برخلاف VQ از برچسب‌ها استفاده می‌کند. K-means یک مقداردهی اولیهٔ مفید است، نه یک گام اجباری."),
    ],
    "scenes": [
        {"id": "title", "start": 0, "end": 8,
         "slide": ["Learning Vector Quantization", "Supervised prototype-based classification"],
         "cues": [
             (0.5, 3.5, "LVQ یک روش طبقه‌بندی با نظارت است که روی پیش‌نمونه‌ها بنا شده است."),
             (3.7, 7.5, "در این ویدیو LVQ را به خانوادهٔ روش‌های مبتنی بر پیش‌نمونه وصل می‌کنیم."),
         ]},
        {"id": "motivation", "start": 8, "end": 30,
         "slide": ["Why prototype-based classification?", "Represent each class by labelled prototypes"],
         "cues": [
             (8.4, 13.0, "هر کلاس را با مجموعهٔ کوچکی از پیش‌نمونه‌های برچسب‌دار نمایش می‌دهیم."),
             (13.2, 18.6, "یک مشاهدهٔ جدید به کلاس نزدیک‌ترین پیش‌نمونهٔ خودش اختصاص می‌یابد."),
             (18.8, 24.0, "این کار دادهٔ آموزش را فشرده می‌کند و طبقه‌بند سریع و قابل فهم می‌سازد."),
             (24.2, 29.4, "این ایدهٔ مشترک VQ، SOM و روش‌های مبتنی بر پیش‌نمونه است."),
         ]},
        {"id": "npc-rule", "start": 30, "end": 55,
         "slide": ["Nearest-prototype classifier", "Assign the label of the closest prototype"],
         "cues": [
             (30.4, 36.0, "با K ضربدر R پیش‌نمونهٔ برچسب‌دار، هر کدام با یک برچسب کلاس."),
             (36.2, 42.0, "نقطهٔ x به برچسب نزدیک‌ترین پیش‌نمونه در فضای ویژگی طبقه‌بندی می‌شود."),
             (42.2, 48.0, "این قاعدهٔ نزدیک‌ترین پیش‌نمونه است."),
             (48.2, 54.4, "هستهٔ مشترک NCM، پیش‌نمونه‌های K-means و LVQ است."),
         ]},
        {"id": "ncm", "start": 55, "end": 80,
         "slide": ["Nearest Class Mean (NCM)", "One prototype per class: the class mean"],
         "cues": [
             (55.4, 61.0, "NCM از یک پیش‌نمونه به ازای هر کلاس استفاده می‌کند."),
             (61.2, 67.0, "پیش‌نمونه در میانگین کلاس قرار می‌گیرد."),
             (67.2, 73.0, "این روش شفاف و قابل فهم است."),
             (73.2, 79.4, "اما یک نقطه به ازای هر کلاس وقتی کلاس چندوجهی است بسیار ساده است."),
         ]},
        {"id": "voronoi", "start": 80, "end": 100,
         "slide": ["Voronoi cells and decision boundaries", "Each prototype owns a region"],
         "cues": [
             (80.4, 86.0, "هر پیش‌نمونه یک سلول Voronoi دارد."),
             (86.2, 92.0, "مجموعهٔ نقاطی که به آن نزدیک‌ترند تا به هر پیش‌نمونهٔ دیگر."),
             (92.2, 99.4, "یک ناحیهٔ کلاس، اجتماع سلول‌هایی با آن برچسب است."),
         ]},
        {"id": "lvq-rules", "start": 100, "end": 130,
         "slide": ["LVQ update rules", "Attract when classes agree, repel when they disagree"],
         "cues": [
             (100.4, 106.0, "LVQ1 از پیش‌نمونه‌های برچسب‌دار شروع می‌کند."),
             (106.2, 112.0, "وقتی نقطه و پیش‌نمونه کلاس یکسانی دارند، پیش‌نمونه به سمت نقطه حرکت می‌کند."),
             (112.2, 118.0, "وقتی متفاوت‌اند، دور می‌شود."),
             (118.2, 124.0, "نرخ یادگیری به سمت صفر کاهش می‌یابد."),
             (124.2, 129.4, "فقط برنده در LVQ1 به‌روز می‌شود."),
         ]},
        {"id": "single-step", "start": 130, "end": 155,
         "slide": ["One LVQ update step", "Winner moves toward or away from x"],
         "cues": [
             (130.4, 136.0, "یک نقطهٔ آموزشی x انتخاب می‌شود."),
             (136.2, 142.0, "نزدیک‌ترین پیش‌نمونه برنده می‌شود."),
             (142.2, 148.0, "بسته به برچسب‌ها، برنده به سمت x حرکت یا از آن دور می‌شود."),
             (148.2, 154.4, "فقط برنده در LVQ1 به‌روز می‌شود."),
         ]},
        {"id": "training", "start": 155, "end": 180,
         "slide": ["Training evolution", "Prototypes move away from boundaries"],
         "cues": [
             (155.4, 161.0, "تکرار به‌روزرسانی پیش‌نمونه‌ها را از مرزها دور می‌کند."),
             (161.2, 167.0, "و از پیش‌نمونه‌های کلاس رقیب."),
             (167.2, 173.0, "میانهٔ فاصلهٔ هر پیش‌نمونه تا نزدیک‌ترین پیش‌نمونهٔ دشمن رشد می‌کند."),
             (173.2, 179.4, "این همان اثری است که LVQ برای آن طراحی شده است."),
         ]},
        {"id": "comparison", "start": 180, "end": 195,
         "slide": ["Comparison: NCM vs K-means vs LVQ", "Training and test errors"],
         "cues": [
             (180.4, 186.0, "NCM، K-means با پنج پیش‌نمونه و LVQ1 مقایسه می‌شوند."),
             (186.2, 191.0, "بر اساس خطای آموزش و آزمون."),
             (191.2, 194.4, "خطای آزمون معیار صادقانه است."),
         ]},
        {"id": "summary", "start": 195, "end": 200,
         "slide": ["Summary", "LVQ: supervised, label-aware prototype adaptation"],
         "cues": [
             (195.4, 199.4, "LVQ با نظارت است و به برچسب‌ها حساس است."),
         ]},
    ],
}
