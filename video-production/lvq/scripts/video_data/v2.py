VIDEO = {
    "key": "video2",
    "comp": "LvqPython",
    "filename": "02-lvq-python-implementation",
    "narration_slug": "02-lvq-python-implementation",
    "title_en": "LVQ Python Implementation",
    "title_fa": "پیاده‌سازی پایتون LVQ",
    "thumb_time": 90,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.ipynb",
    "tags": ["LVQ Python", "NumPy", "prototype classification", "LVQ1", "online learning",
             "پیاده‌سازی پایتون", "یادگیری بردار کوانتیزاسیون"],
    "objectives": [
        "Read the data-generation and standardization code.",
        "Understand NCM and K-means prototype computation.",
        "Connect the LVQ1 update rule to code.",
        "Explain prediction by nearest prototype.",
        "Interpret training run and results.",
    ],
    "description_en": (
        "A silent instructional video (English on-screen content, Persian subtitles) that walks through "
        "the Python implementation of LVQ1: data generation, standardization, NCM, K-means prototypes, "
        "the LVQ1 update loop, prediction, training run, and results.\n\n"
        "Course page: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.html\n"
        "Notebook: https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.ipynb\n"
        "Source and licence: MFDS course materials, Computer Science Department, Ferdowsi University of Mashhad."
    ),
    "description_fa": (
        "ویدیوی آموزشی بی‌صدا (متن انگلیسی روی تصویر و زیرنویس فارسی) که پیاده‌سازی پایتون LVQ1 را "
        "خط‌به‌خط توضیح می‌دهد: تولید داده، استانداردسازی، NCM، پیش‌نمونه‌های K-means، حلقهٔ "
        "به‌روزرسانی LVQ1، پیش‌بینی، اجرای آموزش و نتایج.\n\n"
        "صفحهٔ درس: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.html\n"
        "مخزن درس: https://github.com/fum-cs/mfds\n"
        "منبع و مجوز: مطالب درس MFDS، گروه علوم کامپیوتر، دانشگاه فردوسی مشهد."
    ),
    "attribution": (
        "Course material: MFDS, Department of Computer Science, Ferdowsi University of Mashhad; instructor "
        "Mahmood Amintoosi. Code shown matches the course notebook Learning-Vector-Quantization.ipynb. "
        "Repository notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "In this video we walk through the Python implementation of LVQ1 and connect each mathematical step to executable code."),
        ("setup", "First we create the data: three classes, two features, one hundred points per class, with ten cluster centres per class and Gaussian noise. Features are standardized using training statistics only."),
        ("ncm-code", "Nearest Class Mean computes one arithmetic mean per class. It is the simplest baseline and gives three prototypes."),
        ("kmeans-code", "K-means runs separately within each class, giving R centres per class. Labels split the data; K-means itself is unsupervised."),
        ("lvq-code", "LVQ1 is online: for each observation, find the nearest prototype. If labels agree, attract; if they disagree, repel. The learning rate decays as epsilon-zero over one plus epoch."),
        ("predict-code", "Prediction uses squared Euclidean distance to all prototypes and returns the class label of the argmin."),
        ("training-run", "Starting from K-means positions, LVQ adapts prototypes over one hundred fifty epochs. Prototypes move away from boundaries."),
        ("results", "Training and test errors for NCM, K-means, and LVQ1 are compared. The median gap to the nearest enemy prototype grows after LVQ."),
        ("summary", "The pipeline is reproducible: data, NCM, K-means, LVQ1, and prediction are all in one script with fixed seeds."),
    ],
    "narration_fa": [
        ("title", "در این ویدیو پیاده‌سازی پایتون LVQ1 را بررسی می‌کنیم و هر مرحلهٔ ریاضی را به کد اجرایی وصل می‌کنیم."),
        ("setup", "ابتدا داده را تولید می‌کنیم: سه کلاس، دو ویژگی، صد نقطه به ازای هر کلاس، با ده مرکز خوشه به ازای هر کلاس و نویز گاوسی. ویژگی‌ها فقط با آمار آموزش استاندارد می‌شوند."),
        ("ncm-code", "میانگین کلاس یک میانگین حسابی به ازای هر کلاس محاسبه می‌کند. این ساده‌ترین پایه است و سه پیش‌نمونه می‌دهد."),
        ("kmeans-code", "K-means به‌طور جداگانه در هر کلاس اجرا می‌شود و R مرکز به ازای هر کلاس می‌دهد. برچسب‌ها داده را تقسیم می‌کنند؛ K-means خودش بدون نظارت است."),
        ("lvq-code", "LVQ1 آنلاین است: برای هر مشاهده، نزدیک‌ترین پیش‌نمونه را پیدا می‌کند. اگر برچسب‌ها یکسان باشند جذب و اگر متفاوت باشند دفع. نرخ یادگیری به صورت اپسیلون‌صفر تقسیم بر یک به‌اضافهٔ دوره کاهش می‌یابد."),
        ("predict-code", "پیش‌بینی از فاصلهٔ اقلیدسی مربعی تا همهٔ پیش‌نمونه‌ها استفاده می‌کند و برچسب کلاس argmin را برمی‌گرداند."),
        ("training-run", "با شروع از جایگاه‌های K-means، LVQ پیش‌نمونه‌ها را در صد و پنجاه دوره به‌روز می‌کند. پیش‌نمونه‌ها از مرزها دور می‌شوند."),
        ("results", "خطاهای آموزش و آزمون برای NCM، K-means و LVQ1 مقایسه می‌شوند. میانهٔ فاصلهٔ هر پیش‌نمونه تا نزدیک‌ترین پیش‌نمونهٔ دشمن بعد از LVQ رشد می‌کند."),
        ("summary", "خط لوله قابل تکرار است: داده، NCM، K-means، LVQ1 و پیش‌بینی همه در یک اسکریپت با seedهای ثابت."),
    ],
    "scenes": [
        {"id": "title", "start": 0, "end": 6,
         "slide": ["LVQ Python Implementation", "Code walkthrough and visualization"],
         "cues": [
             (0.5, 3.0, "در این ویدیو پیاده‌سازی پایتون LVQ1 را بررسی می‌کنیم."),
             (3.2, 5.8, "هر مرحلهٔ ریاضی را به کد اجرایی وصل می‌کنیم."),
         ]},
        {"id": "setup", "start": 6, "end": 30,
         "slide": ["Setup: data and standardization", "make_mixture, standardize"],
         "cues": [
             (6.4, 12.0, "سه کلاس، دو ویژگی، صد نقطه به ازای هر کلاس."),
             (12.2, 18.0, "ده مرکز خوشه به ازای هر کلاس با نویز گاوسی."),
             (18.2, 24.0, "ویژگی‌ها فقط با آمار آموزش استاندارد می‌شوند."),
             (24.2, 29.4, "seed ثابت تضمین تکرارپذیری را می‌دهد."),
         ]},
        {"id": "ncm-code", "start": 30, "end": 55,
         "slide": ["NCM prototype computation", "One mean per class"],
         "cues": [
             (30.4, 36.0, "NCM یک میانگین حسابی به ازای هر کلاس محاسبه می‌کند."),
             (36.2, 42.0, "این ساده‌ترین پایه است."),
             (42.2, 48.0, "سه پیش‌نمونه می‌دهد."),
             (48.2, 54.4, "اما برای کلاس‌های چندوجهی بسیار ساده است."),
         ]},
        {"id": "kmeans-code", "start": 55, "end": 80,
         "slide": ["K-means prototypes", "R centres per class"],
         "cues": [
             (55.4, 61.0, "K-means به‌طور جداگانه در هر کلاس اجرا می‌شود."),
             (61.2, 67.0, "R مرکز به ازای هر کلاس."),
             (67.2, 73.0, "برچسب‌ها داده را تقسیم می‌کنند."),
             (73.2, 79.4, "K-means خودش بدون نظارت است."),
         ]},
        {"id": "lvq-code", "start": 80, "end": 110,
         "slide": ["LVQ1 update loop", "Online attract/repel"],
         "cues": [
             (80.4, 86.0, "LVQ1 آنلاین است."),
             (86.2, 92.0, "برای هر مشاهده نزدیک‌ترین پیش‌نمونه را پیدا می‌کند."),
             (92.2, 98.0, "اگر برچسب‌ها یکسان باشند جذب، اگر متفاوت باشند دفع."),
             (98.2, 104.0, "نرخ یادگیری به صورت اپسیلون‌صفر تقسیم بر یک به‌اضافهٔ دوره کاهش می‌یابد."),
             (104.2, 109.4, "فقط برنده در LVQ1 به‌روز می‌شود."),
         ]},
        {"id": "predict-code", "start": 110, "end": 130,
         "slide": ["Prediction function", "Nearest prototype"],
         "cues": [
             (110.4, 116.0, "پیش‌بینی از فاصلهٔ اقلیدسی مربعی استفاده می‌کند."),
             (116.2, 122.0, "تا همهٔ پیش‌نمونه‌ها."),
             (122.2, 129.4, "برچسب کلاس argmin را برمی‌گرداند."),
         ]},
        {"id": "training-run", "start": 130, "end": 155,
         "slide": ["Training run", "150 epochs, eps0=0.1"],
         "cues": [
             (130.4, 136.0, "با شروع از جایگاه‌های K-means."),
             (136.2, 142.0, "LVQ پیش‌نمونه‌ها را در صد و پنجاه دوره به‌روز می‌کند."),
             (142.2, 148.0, "پیش‌نمونه‌ها از مرزها دور می‌شوند."),
             (148.2, 154.4, "میانهٔ فاصلهٔ هر پیش‌نمونه تا نزدیک‌ترین پیش‌نمونهٔ دشمن رشد می‌کند."),
         ]},
        {"id": "results", "start": 155, "end": 175,
         "slide": ["Results and errors", "Training and test error"],
         "cues": [
             (155.4, 161.0, "خطاهای آموزش و آزمون برای NCM، K-means و LVQ1."),
             (161.2, 167.0, "مقایسه می‌شوند."),
             (167.2, 174.4, "خطای آزمون معیار صادقانه است."),
         ]},
        {"id": "summary", "start": 175, "end": 180,
         "slide": ["Summary", "Reproducible LVQ pipeline"],
         "cues": [
             (175.4, 179.4, "خط لوله قابل تکرار است."),
         ]},
    ],
}
