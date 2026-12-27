VIDEO = {
    "key": "video1",
    "comp": "DbFundamentals",
    "filename": "01-dbscan-density-based-clustering-fa",
    "narration_slug": "01-dbscan-density-based-clustering",
    "title_en": "DBSCAN: Density-Based Clustering with Noise Detection",
    "title_fa": "DBSCAN: خوشه‌بندی چگالی‌مبنا با تشخیص نویز",
    "thumb_time": 60,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/DBSCAN.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/DBSCAN.ipynb",
    "tags": ["DBSCAN", "Density-based clustering", "Core point", "Border point", "Noise",
             "eps", "min_samples", "k-distance plot", "OPTICS", "HDBSCAN",
             "خوشه‌بندی چگالی‌مبنا", "DBSCAN", "نویز"],
    "objectives": [
        "Explain why density-based clustering is useful.",
        "Define eps, min_samples, core, border and noise points.",
        "State density-reachability and density-connectivity.",
        "Describe the DBSCAN cluster expansion procedure.",
        "Explain how eps and min_samples affect the result.",
        "Use the k-distance plot as a heuristic for eps.",
        "Explain why one global density threshold can fail.",
        "Compare DBSCAN with OPTICS and HDBSCAN.",
    ],
    "description_en": (
        "An instructional video on DBSCAN: density-based clustering, core, border and noise points, "
        "density-reachability and density-connectivity, the DBSCAN algorithm, parameter selection and "
        "the k-distance plot, the variable-density limitation, and concise comparisons with OPTICS and HDBSCAN."
    ),
    "description_fa": (
        "ویدیوی آموزشی دربارهٔ DBSCAN: خوشه‌بندی چگالی‌مبنا، نقاط هسته‌ای، مرزی و نویز، "
        "دسترس‌پذیری و همبندی چگالی، الگوریتم DBSCAN، انتخاب پارامترها و نمودار k-فاصله، "
        "محدودیت چگالی ناهمگن، و مقایسهٔ مختصر با OPTICS و HDBSCAN."
    ),
    "attribution": (
        "Course material: MFDS (Mathematical Foundations of Data Science), Department of Computer Science, "
        "Ferdowsi University of Mashhad; instructor Mahmood Amintoosi. Notebook: DBSCAN.ipynb. "
        "Repository notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "DBSCAN groups points by local density, recovers non-convex shapes, and labels isolated points as noise. In this video we learn its definitions, algorithm, parameters, limitations, and how OPTICS and HDBSCAN address varying density."),
        ("motivation", "K-means partitions by distance to centres, so it cannot follow a crescent. DBSCAN asks only whether a point has enough neighbours. On two interleaving moons it recovers both crescents and decides the number of clusters from the data, without a preset K."),
        ("neighborhood", "Fix eps, the neighbourhood radius, and min_samples, the minimum number of points in that neighbourhood. The eps-ball of a point contains itself and all points within eps. If the count is at least min_samples, the point is a core point. A point that is not core but lies in a core point's ball is a border point. Everything else is noise. Only core points can extend a cluster."),
        ("reachability", "Direct density-reachability is one step outward from a core point: q is directly reachable from p if q is in the eps-ball of p and p is core. Density-reachability is the transitive closure, a chain of such steps. Density-connectivity means both points are reachable from some common core point. A cluster is a maximal density-connected set, and noise is what remains. Reachability runs outward from core points, so a sparse edge point can join a cluster but cannot extend it, and a sparse gap cannot chain two dense regions."),
        ("algorithm", "DBSCAN makes one sweep over the points. An unvisited core point starts a new cluster and seeds a queue with its eps-neighbours. While the queue is non-empty, pop a point: if it was noise, relabel it as border; if unvisited, label it and, only if it is core, add its neighbours. Border points never expand. A border point can be claimed by more than one cluster, and its final label may depend on processing order, but core points are determined by connectivity."),
        ("parameters", "Small eps fragments clusters and creates noise; large eps merges clusters. Large min_samples raises the density threshold; small min_samples admits sparse regions. The k-distance plot fixes k equal to min_samples, computes each point's distance to its k-th neighbour, sorts these distances, and looks for a knee where close turns into far. The knee is a heuristic, not a unique correct value, and the result should be checked for stability."),
        ("variable_density", "A single global eps cannot fit clusters with very different densities. On three clouds with different spread, a small eps keeps the tight cloud but shatters the medium one and marks the loose cloud as noise. A large eps absorbs the loose cloud but merges the dense structures. Values in between still fail on at least one cloud. This is a limitation of the single-threshold model, not a tuning mistake."),
        ("optics", "OPTICS does not commit to one eps. It orders points by reachability and produces a reachability plot. Valleys in that plot reveal clusters at different density levels, so structure at several scales can be read from one run. It is not simply DBSCAN with a different parameter."),
        ("hdbscan", "HDBSCAN builds a hierarchy of density-based clusters across all scales and selects clusters by persistence, or stability, rather than by one threshold. It often handles varying densities better than DBSCAN, but it does not solve every variable-density problem and it is not DBSCAN with an automatically chosen eps."),
        ("summary", "DBSCAN finds density-connected clusters and labels noise using one global density threshold. OPTICS reveals structure across density levels through reachability. HDBSCAN selects persistent clusters from a density hierarchy. Choose DBSCAN when densities are reasonably consistent; use OPTICS or HDBSCAN when one global threshold is inadequate."),
    ],
    "narration_fa": [
        ("title", "DBSCAN نقاط را بر اساس چگالی محلی گروه‌بندی می‌کند، شکل‌های غیرمحدب را بازیابی می‌کند و نقاط جدا را نویز می‌نامد. در این ویدیو تعاریف، الگوریتم، پارامترها، محدودیت‌ها و مقایسه با OPTICS و HDBSCAN را می‌آموزیم."),
        ("motivation", "K-means بر اساس فاصله تا مراکز برش می‌زند، پس نمی‌تواند یک هلال را دنبال کند. DBSCAN فقط می‌پرسد آیا نقطه به اندازهٔ کافی همسایه دارد. روی دو هلال درهم، هر دو را بازیابی می‌کند و تعداد خوشه‌ها را از داده تعیین می‌کند، بدون آنکه K از پیش داده شود."),
        ("neighborhood", "eps شعاع همسایگی و min_samples حداقل تعداد نقاط در آن همسایگی است. گوی eps یک نقطه شامل خود آن نقطه و همهٔ نقاط در فاصلهٔ eps می‌شود. اگر شمارش حداقل min_samples باشد، نقطه هسته‌ای است. نقطه‌ای که خودش هسته‌ای نیست ولی در گوی یک نقطهٔ هسته‌ای قرار دارد، مرزی است. بقیه نویزند. فقط نقاط هسته‌ای می‌توانند خوشه را گسترش دهند."),
        ("reachability", "دسترس‌پذیری مستقیم یک گام به بیرون از یک نقطهٔ هسته‌ای است: q از p مستقیماً دسترس‌پذیر است اگر q در گوی eps نقطهٔ p باشد و p هسته‌ای باشد. دسترس‌پذیری چگالی بستار تراگذری این رابطه، یعنی زنجیره‌ای از چنین گام‌هایی است. همبندی چگالی یعنی هر دو نقطه از یک نقطهٔ هسته‌ای مشترک دسترس‌پذیر باشند. خوشه مجموعه‌ای بیشینه از نقاط همبند از نظر چگالی است و نویز چیزی است که می‌ماند. دسترس‌پذیری از نقاط هسته‌ای به بیرون می‌رود، پس نقطهٔ تُنُک در لبه می‌تواند به خوشه بپیوندد ولی نمی‌تواند آن را گسترش دهد، و یک شکاف تُنُک دو ناحیهٔ چگال را به هم زنجیر نمی‌کند."),
        ("algorithm", "DBSCAN یک بار نقاط را جارو می‌کند. یک نقطهٔ هسته‌ای دیده‌نشده خوشهٔ جدیدی آغاز می‌کند و صف را با همسایه‌های eps آن پر می‌کند. تا صف خالی نشود، یک نقطه خارج می‌شود: اگر نویز بود، به مرزی تبدیل می‌شود؛ اگر دیده‌نشده بود، برچسب می‌گیرد و تنها اگر هسته‌ای باشد همسایه‌هایش افزوده می‌شوند. نقاط مرزی هرگز گسترش نمی‌دهند. یک نقطهٔ مرزی می‌تواند توسط بیش از یک خوشه تصاحب شود و برچسب نهایی آن ممکن است به ترتیب پردازش وابسته باشد، ولی نقاط هسته‌ای با همبندی تعیین می‌شوند."),
        ("parameters", "eps کوچک خوشه‌ها را تکه‌تکه و نویز ایجاد می‌کند؛ eps بزرگ خوشه‌ها را ادغام می‌کند. min_samples بزرگ آستانهٔ چگالی را بالا می‌برد؛ min_samples کوچک نواحی تُنُک را می‌پذیرد. در نمودار k-فاصله، k برابر min_samples گرفته می‌شود، فاصلهٔ هر نقطه تا k-امین همسایه‌اش محاسبه و فاصله‌ها مرتب می‌شوند، و به دنبال زانویی می‌گردیم که نزدیک به دور تبدیل می‌شود. این زانو اکتشافی است، نه یک مقدار یکتای درست، و باید پایداری نتیجه را بررسی کرد."),
        ("variable_density", "یک eps سراسری نمی‌تواند خوشه‌هایی با چگالی بسیار متفاوت را برازش دهد. روی سه ابر با پراکندگی متفاوت، eps کوچک ابر متراکم را نگه می‌دارد ولی ابر متوسط را می‌شکند و ابر پراکنده را نویز می‌نامد. eps بزرگ ابر پراکنده را جذب می‌کند ولی ساختارهای چگال را ادغام می‌کند. مقادیر میانی هم دست‌کم روی یکی از ابرها شکست می‌خورند. این محدودیت مدل تک‌آستانه‌ای است، نه یک خطای تنظیم."),
        ("optics", "OPTICS به یک eps واحد متعهد نمی‌شود. نقاط را بر اساس دسترس‌پذیری مرتب می‌کند و نمودار دسترس‌پذیری می‌سازد. دره‌های این نمودار خوشه‌ها را در سطح‌های مختلف چگالی آشکار می‌کنند، پس ساختار در چند مقیاس را می‌توان از یک اجرا خواند. OPTICS صرفاً DBSCAN با پارامتری دیگر نیست."),
        ("hdbscan", "HDBSCAN یک سلسله‌مراتب از خوشه‌های چگالی‌مبنا در همهٔ مقیاس‌ها می‌سازد و خوشه‌ها را بر اساس پایداری، یا استقامت، انتخاب می‌کند نه بر اساس یک آستانه. اغلب چگالی‌های متفاوت را بهتر از DBSCAN مدیریت می‌کند، ولی هر مسئلهٔ چگالی متغیر را حل نمی‌کند و DBSCAN با eps خودکار انتخاب‌شده نیست."),
        ("summary", "DBSCAN با یک آستانهٔ چگالی سراسری، خوشه‌های همبند از نظر چگالی را می‌یابد و نویز را برچسب می‌زند. OPTICS با دسترس‌پذیری، ساختار را در سطح‌های مختلف چگالی آشکار می‌کند. HDBSCAN از یک سلسله‌مراتب چگالی، خوشه‌های پایدار را انتخاب می‌کند. وقتی چگالی‌ها تقریباً یکنواخت‌اند DBSCAN را برگزینید؛ وقتی یک آستانهٔ سراسری کافی نیست، OPTICS یا HDBSCAN را به کار ببرید."),
    ],
    "scenes": [
        {
            "id": 'title', "start": 0.0, "end": 16.58,
            "slide": ['DBSCAN: Density-Based Clustering with Noise Detection', 'Density-based clustering with noise detection'],
            "cues": [
                (0.83, 7.46, 'DBSCAN خوشه\u200cبندی چگالی\u200cمبنا با تشخیص نویز را معرفی می\u200cکند.'),
                (7.88, 15.75, 'تعاریف، الگوریتم، پارامترها و محدودیت\u200cها را می\u200cآموزیم.')
            ],
        },
        {
            "id": 'motivation', "start": 16.58, "end": 35.48,
            "slide": ['Motivation: non-convex clusters', 'Why K-means fails and DBSCAN succeeds'],
            "cues": [
                (16.96, 21.12, 'K-means با مراکز کار می\u200cکند و نمی\u200cتواند هلال را دنبال کند.'),
                (21.3, 26.41, 'DBSCAN فقط همسایگی کافی را بررسی می\u200cکند.'),
                (26.6, 34.72, 'روی دو هلال، هر دو خوشه بازیابی می\u200cشوند.')
            ],
        },
        {
            "id": 'neighborhood', "start": 35.48, "end": 61.22,
            "slide": ['Density and point types', 'eps, min_samples, core / border / noise'],
            "cues": [
                (35.91, 43.2, 'eps شعاع همسایگی و min_samples حداقل تعداد نقاط است.'),
                (43.42, 51.78, 'نقطهٔ هسته\u200cای حداقل min_samples همسایه در گوی eps دارد.'),
                (52.0, 60.36, 'نقطهٔ مرزی به خوشه می\u200cپیوندد ولی گسترش نمی\u200cدهد.')
            ],
        },
        {
            "id": 'reachability', "start": 61.22, "end": 99.29,
            "slide": ['Density-based definitions', 'Directly, reachable, connected'],
            "cues": [
                (61.85, 73.91, 'دسترس\u200cپذیری مستقیم یک گام از نقطهٔ هسته\u200cای است.'),
                (74.23, 86.6, 'دسترس\u200cپذیری بستار تراگذری این گام\u200cهاست.'),
                (86.92, 98.02, 'خوشه مجموعهٔ بیشینهٔ نقاط همبند است.')
            ],
        },
        {
            "id": 'algorithm', "start": 99.29, "end": 136.04,
            "slide": ['The DBSCAN algorithm', 'A single sweep with BFS expansion'],
            "cues": [
                (99.82, 110.84, 'DBSCAN یک بار نقاط را جارو می\u200cکند.'),
                (111.1, 124.49, 'نقطهٔ هسته\u200cای خوشهٔ جدید و صف همسایه\u200cها را آغاز می\u200cکند.'),
                (124.75, 134.99, 'فقط نقاط هسته\u200cای صف را گسترش می\u200cدهند.')
            ],
        },
        {
            "id": 'parameters', "start": 136.04, "end": 167.3,
            "slide": ['Parameter selection', 'eps, min_samples, k-distance plot'],
            "cues": [
                (136.49, 145.86, 'eps کوچک تکه\u200cتکه می\u200cکند و eps بزرگ ادغام می\u200cکند.'),
                (146.09, 156.14, 'min_samples بزرگ آستانهٔ چگالی را بالا می\u200cبرد.'),
                (156.36, 166.41, 'نمودار k-فاصله زانو را به\u200cعنوان اکتشافی نشان می\u200cدهد.')
            ],
        },
        {
            "id": 'variable_density', "start": 167.3, "end": 196.48,
            "slide": ['The different-density limitation', 'One global threshold is not enough'],
            "cues": [
                (167.79, 178.0, 'یک eps سراسری خوشه\u200cهای چگالی متفاوت را نمی\u200cبرازد.'),
                (178.24, 187.73, 'eps کوچک ابر پراکنده را نویز می\u200cنامد.'),
                (187.97, 195.51, 'eps بزرگ ساختارهای چگال را ادغام می\u200cکند.')
            ],
        },
        {
            "id": 'optics', "start": 196.48, "end": 215.62,
            "slide": ['OPTICS', 'Ordering and reachability across densities'],
            "cues": [
                (196.86, 204.9, 'OPTICS به یک eps واحد متعهد نمی\u200cشود.'),
                (205.09, 214.85, 'دره\u200cهای نمودار دسترس\u200cپذیری خوشه\u200cها را آشکار می\u200cکنند.')
            ],
        },
        {
            "id": 'hdbscan', "start": 215.62, "end": 237.0,
            "slide": ['HDBSCAN', 'Hierarchical density and cluster stability'],
            "cues": [
                (216.05, 225.03, 'HDBSCAN سلسله\u200cمراتب چگالی را می\u200cسازد.'),
                (225.24, 236.14, 'خوشه\u200cها را بر اساس پایداری انتخاب می\u200cکند.')
            ],
        },
        {
            "id": 'summary', "start": 237.0, "end": 263.1,
            "slide": ['Summary', 'DBSCAN, OPTICS, and HDBSCAN compared'],
            "cues": [
                (237.65, 251.35, 'DBSCAN با یک آستانهٔ سراسری خوشه\u200cها را می\u200cیابد.'),
                (251.68, 261.8, 'OPTICS و HDBSCAN چگالی متغیر را بهتر بررسی می\u200cکنند.')
            ],
        },
    ],
}

VIDEOS = [VIDEO]
