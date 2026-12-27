VIDEO = {
    "key": "video1",
    "comp": "HcFundamentals",
    "filename": "01-hierarchical-clustering",
    "narration_slug": "01-hierarchical-clustering",
    "title_en": "Hierarchical Clustering",
    "title_fa": "خوشه‌بندی سلسله‌مراتبی",
    "thumb_time": 60,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Hierarchical-Clustering.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Hierarchical-Clustering.ipynb",
    "tags": ["Hierarchical clustering", "Agglomerative", "Divisive", "Dendrogram", "Single linkage",
             "Complete linkage", "Group average", "Ward linkage", "Image clustering",
             "خوشه‌بندی سلسله‌مراتبی", "دندروگرام", "پیوند"],
    "objectives": [
        "Explain why a single partition can hide structure and how a hierarchy helps.",
        "Distinguish agglomerative (bottom-up) and divisive (top-down) clustering.",
        "Read a dendrogram and interpret a horizontal cut.",
        "Define single, complete, and group-average linkage and their characteristic behaviour.",
        "Explain scale invariance of single and complete linkage.",
        "Apply Ward hierarchical clustering to the nine-image example.",
    ],
    "description_en": (
        "An instructional video on hierarchical clustering: agglomerative and divisive strategies, "
        "dendrograms and cuts, linkage criteria (single, complete, group average, Ward), "
        "a bridge example comparing the three linkages, scale invariance, Macnaughton-Smith divisive "
        "splitting, and a Ward dendrogram of nine photographs by mean CIELAB colour."
    ),
    "description_fa": (
        "ویدیوی آموزشی دربارهٔ خوشه‌بندی سلسله‌مراتبی: راهبردهای تجمعی و تقسیمی، دندروگرام و برش، "
        "معیارهای پیوند (تک، کامل، میانگین گروهی، وارد)، مثال پل برای مقایسهٔ سه پیوند، "
        "ناورداپی تحت تبدیل‌های یکنواخت، تقسیم تقسیمی مک‌ناتن–اسمیت، و دندروگرام وارد نه تصویر "
        "بر اساس میانگین رنگ CIELAB."
    ),
    "attribution": (
        "Course material: MFDS (Mathematical Foundations of Data Science), Department of Computer Science, "
        "Ferdowsi University of Mashhad; instructor Mahmood Amintoosi. Notebooks: Hierarchical-Clustering.ipynb, "
        "Image-Clustering.ipynb. Repository notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "Hierarchical clustering builds a nested sequence of partitions and displays it as a dendrogram. In this video we learn how it works, how to read the tree, and how the choice of linkage changes the result."),
        ("motivation", "When the number of groups is not known in advance, a single partition can hide useful structure. Hierarchical clustering builds a nested family of partitions, so the analyst can inspect several values of K without rerunning the procedure. A dendrogram shows the whole family at once."),
        ("agglomerative", "Agglomerative clustering is bottom-up. It starts with N singleton clusters and repeatedly merges the pair with the smallest inter-cluster dissimilarity. After N minus 1 merges, all observations belong to one cluster. Every step is a binary merge, so the result is a binary tree."),
        ("divisive", "Divisive clustering works top-down. It starts with all observations in one cluster and repeatedly splits a selected cluster into two. Different divisive algorithms need not make the same decisions, and the sequence of splits need not be monotone unless the method guarantees nesting."),
        ("dendrogram", "In an agglomerative dendrogram, leaves are observations, internal nodes are merges, and the height of a node is the dissimilarity at which its two children were joined. A horizontal cut produces a partition: lower cuts give more, smaller clusters; higher cuts give fewer, larger clusters. The heights are the algorithm's decisions, not proof that the data have a true tree structure."),
        ("linkage", "Agglomerative clustering needs a rule for comparing two clusters. Single linkage uses the minimum cross-cluster dissimilarity and can chain groups through nearby points. Complete linkage uses the maximum and favours compact clusters but is sensitive to distant pairs. Group average uses the mean of all cross-cluster pairs and offers a compromise. No single rule is universally best."),
        ("bridge", "Here is the same data for all three rules: three compact groups plus a bridge joining the first two. Single linkage absorbs the bridge early and merges the two connected groups. Complete and group average resist this chaining and keep the compact groups separate."),
        ("invariance", "Single and complete linkage depend only on the ordering of dissimilarities, so a strictly increasing transformation preserves their merge order. Group average does not have this property, because the average of transformed values is not the transform of the average."),
        ("macnaughton", "The Macnaughton-Smith divisive algorithm avoids K-means' dependence on starting values. It picks the observation farthest on average from the rest, seeds a new group with it, then moves each remaining observation to that group when its average distance to the new group exceeds its average distance to the old one. The result is nested by construction."),
        ("images_intro", "Now an application: nine photographs, three flowers, three oceans, three tigers. The task is to recover the three groups from the pixels alone, with no labels."),
        ("images_features", "Each image becomes one feature vector: the image is converted to CIELAB, and the mean colour vector per image is used. The filenames and categories are never used as features; they are used only for scoring after clustering."),
        ("images_ward", "Ward linkage is applied to these nine feature vectors. It merges clusters by the smallest increase in within-cluster sum of squares. The dendrogram shows the merge history, and a horizontal cut at three clusters recovers the three series exactly. Reordering the images by the dendrogram leaves shows tigers, then flowers, then oceans."),
        ("tumor", "In the tumour microarray setting, the number of groups is often unknown. K-means with different K does not give a nested family, so its partitions need not refine one another. A dendrogram provides a nested family, which is useful when the number of groups is uncertain. The hierarchical analysis itself is left as an exercise."),
        ("summary", "To summarise: agglomerative clustering performs N minus 1 merges; divisive clustering repeatedly splits. A dendrogram is readable because merge heights are monotone, and a horizontal cut chooses K after the fact. Single linkage chains, complete linkage gives compact clusters, group average is the compromise. Hierarchical clustering gives a nested family, which K-means does not."),
    ],
    "narration_fa": [
        ("title", "خوشه‌بندی سلسله‌مراتبی یک دنبالهٔ تو در تو از افرازها می‌سازد و آن را به‌صورت دندروگرام نمایش می‌دهد. در این ویدیو می‌بینیم چگونه کار می‌کند، چگونه درخت را بخوانیم و اینکه انتخاب پیوند نتیجه را چگونه عوض می‌کند."),
        ("motivation", "وقتی تعداد گروه‌ها از پیش مشخص نیست، یک افراز واحد می‌تواند ساختار مفید را پنهان کند. خوشه‌بندی سلسله‌مراتبی یک خانوادهٔ تو در تو از افرازها می‌سازد، طوری که تحلیل‌گر می‌تواند چند مقدار مختلف K را بدون اجرای دوبارهٔ روش بررسی کند. دندروگرام کل این خانواده را یک‌جا نشان می‌دهد."),
        ("agglomerative", "خوشه‌بندی تجمعی یک روش پایین به بالا است. با N خوشهٔ تک‌عضوی شروع می‌کند و در هر مرحله دو خوشه‌ای را که کمترین ناهمسانی بین‌خوشه‌ای را دارند ادغام می‌کند. پس از N منهای یک ادغام، همهٔ مشاهده‌ها در یک خوشه‌اند. هر گام یک ادغام دوتایی است، پس نتیجه یک درخت دودویی است."),
        ("divisive", "خوشه‌بندی تقسیمی برعکس کار می‌کند: بالا به پایین. با یک خوشهٔ حاوی همهٔ مشاهده‌ها شروع می‌کند و در هر مرحله یک خوشهٔ انتخاب‌شده را به دو خوشه تقسیم می‌کند. الگوریتم‌های تقسیمی مختلف ممکن است تصمیم‌های متفاوتی بگیرند و دنبالهٔ تقسیم‌ها فقط در صورتی تو در تو است که روش آن را تضمین کند."),
        ("dendrogram", "در دندروگرام تجمعی، برگ‌ها مشاهده‌ها، گره‌های داخلی ادغام‌ها و ارتفاع یک گره ناهمسانی‌ای است که دو فرزندش در آن ادغام شدند. یک برش افقی یک افراز می‌دهد: برش پایین‌تر خوشه‌های بیشتر و کوچک‌تر، برش بالاتر خوشه‌های کمتر و بزرگ‌تر می‌دهد. ارتفاع‌ها تصمیم‌های الگوریتم‌اند، نه دلیلی بر اینکه داده‌ها واقعاً ساختار درختی دارند."),
        ("linkage", "خوشه‌بندی تجمعی به یک قاعده برای مقایسهٔ دو خوشه نیاز دارد. پیوند تک از کمترین ناهمسانی بین‌خوشه‌ای استفاده می‌کند و می‌تواند گروه‌ها را از راه نقطه‌های نزدیک به هم به هم زنجیر کند. پیوند کامل از بیشترین ناهمسانی استفاده می‌کند و خوشه‌های فشرده را ترجیح می‌دهد ولی به جفت‌های دور حساس است. پیوند میانگین گروهی میانگین همهٔ ناهمسانی‌های بین‌خوشه‌ای را می‌گیرد و یک حد وسط است. هیچ پیوندی همیشه بهترین نیست."),
        ("bridge", "اینجا همان داده برای هر سه پیوند است: سه گروه فشرده به‌علاوهٔ یک پل که دو گروه اول را به هم وصل می‌کند. پیوند تک پل را زود ادغام می‌کند و دو گروه متصل را یکی می‌کند. پیوند کامل و میانگین گروهی در برابر این زنجیره‌سازی مقاومت می‌کنند و گروه‌های فشرده را جدا نگه می‌دارند."),
        ("invariance", "پیوند تک و پیوند کامل فقط به ترتیب ناهمسانی‌ها وابسته‌اند، پس یک تبدیل یکنواخت اکید ترتیب ادغام آن‌ها را حفظ می‌کند. پیوند میانگین گروهی این ویژگی را ندارد، چون میانگین مقادیر تبدیل‌شده برابر تبدیل میانگین نیست."),
        ("macnaughton", "الگوریتم تقسیمی مک‌ناتن–اسمیت وابستگی به مقداردهی اولیه را حذف می‌کند. مشاهده‌ای را که به‌طور میانگین دورترین از بقیه است انتخاب می‌کند و یک گروه جدید با آن شروع می‌کند؛ سپس هر مشاهدهٔ باقی‌مانده را وقتی میانگین فاصله‌اش تا گروه جدید از میانگین فاصله‌اش تا گروه قدیمی بیشتر شود به گروه جدید منتقل می‌کند. نتیجه به‌ساختار تو در تو است."),
        ("images_intro", "حالا یک کاربرد: نه عکس، سه گل، سه اقیانوس، سه ببر. هدف بازیابی سه گروه فقط از روی پیکسل‌ها، بدون هیچ برچسب."),
        ("images_features", "هر عکس به یک بردار ویژگی تبدیل می‌شود: عکس به CIELAB تبدیل می‌شود و بردار میانگین رنگ هر عکس استفاده می‌شود. نام فایل‌ها و دسته‌ها هرگز به‌عنوان ویژگی استفاده نمی‌شوند؛ فقط برای نمره‌دهی پس از خوشه‌بندی به کار می‌روند."),
        ("images_ward", "پیوند وارد بر این نه بردار ویژگی اعمال می‌شود. خوشه‌ها را بر اساس کمترین افزایش در مجموع مربعات درون‌خوشه‌ای ادغام می‌کند. دندروگرام تاریخچهٔ ادغام‌ها را نشان می‌دهد و یک برش افقی در سه خوشه هر سه دسته را دقیقاً بازیابی می‌کند. مرتب‌سازی عکس‌ها بر اساس برگ‌های دندروگرام، اول ببرها، سپس گل‌ها، سپس اقیانوس‌ها را نشان می‌دهد."),
        ("tumor", "در دادهٔ ریزآرایهٔ تومور، تعداد گروه‌ها اغلب نامشخص است. K-means با Kهای مختلف یک خانوادهٔ تو در تو نمی‌دهد، پس افرازهایش لزوماً یکدیگر را پالایش نمی‌کنند. دندروگرام یک خانوادهٔ تو در تو فراهم می‌کند که وقتی تعداد گروه‌ها نامشخص است مفید است. خود تحلیل سلسله‌مراتبی به‌عنوان تمرین گذاشته می‌شود."),
        ("summary", "خلاصه: خوشه‌بندی تجمعی N منهای یک ادغام انجام می‌دهد؛ خوشه‌بندی تقسیمی به‌طور مکرر تقسیم می‌کند. دندروگرام به‌خاطر یکنواختی ارتفاع‌های ادغام خوانا است و برش افقی K را پس از فرایند انتخاب می‌کند. پیوند تک زنجیره می‌سازد، پیوند کامل خوشه‌های فشرده می‌دهد، میانگین گروهی حد وسط است. خوشه‌بندی سلسله‌مراتبی یک خانوادهٔ تو در تو می‌دهد که K-means نمی‌دهد."),
    ],
    "scenes": [
        {
            "id": 'title', "start": 0.0, "end": 15.22,
            "slide": ['Hierarchical Clustering', 'Nested partitions and dendrograms'],
            "cues": [
                (0.95, 7.61, 'خوشه\u200cبندی سلسله\u200cمراتبی یک دنبالهٔ تو در تو از افرازها می\u200cسازد.'),
                (7.99, 14.46, 'و آن را به\u200cصورت دندروگرام نمایش می\u200cدهد.')
            ],
        },
        {
            "id": 'motivation', "start": 15.22, "end": 36.8,
            "slide": ['Why hierarchy?', 'One partition can hide structure; a dendrogram shows a family'],
            "cues": [
                (15.44, 19.54, 'وقتی تعداد گروه\u200cها از پیش مشخص نیست، یک افراز واحد می\u200cتواند ساختار را پنهان کند.'),
                (19.64, 24.93, 'خوشه\u200cبندی سلسله\u200cمراتبی یک خانوادهٔ تو در تو از افرازها می\u200cسازد.'),
                (25.04, 30.33, 'پس تحلیل\u200cگر چند مقدار مختلف K را بدون اجرای دوباره بررسی می\u200cکند.'),
                (30.43, 36.58, 'دندروگرام کل این خانواده را یک\u200cجا نشان می\u200cدهد.')
            ],
        },
        {
            "id": 'agglomerative', "start": 36.8, "end": 55.62,
            "slide": ['Agglomerative (bottom-up)', 'N singletons -> N-1 merges -> one cluster'],
            "cues": [
                (36.97, 40.98, 'خوشه\u200cبندی تجمعی یک روش پایین به بالا است.'),
                (41.07, 45.16, 'با N خوشهٔ تک\u200cعضوی شروع می\u200cکند.'),
                (45.25, 49.35, 'در هر مرحله دو خوشهٔ نزدیک\u200cترین را ادغام می\u200cکند.'),
                (49.43, 55.45, 'پس از N منهای یک ادغام همهٔ مشاهده\u200cها در یک خوشه\u200cاند.')
            ],
        },
        {
            "id": 'divisive', "start": 55.62, "end": 76.12,
            "slide": ['Divisive (top-down)', 'One cluster -> repeated splits'],
            "cues": [
                (55.89, 62.45, 'خوشه\u200cبندی تقسیمی برعکس کار می\u200cکند: بالا به پایین.'),
                (62.59, 69.29, 'با یک خوشهٔ حاوی همهٔ مشاهده\u200cها شروع می\u200cکند.'),
                (69.42, 75.85, 'در هر مرحله یک خوشه را به دو خوشه تقسیم می\u200cکند.')
            ],
        },
        {
            "id": 'dendrogram', "start": 76.12, "end": 99.9,
            "slide": ['Reading a dendrogram', 'Leaves, merges, heights, horizontal cuts'],
            "cues": [
                (76.36, 82.06, 'در دندروگرام، برگ\u200cها مشاهده\u200cها و گره\u200cهای داخلی ادغام\u200cها هستند.'),
                (82.18, 88.01, 'ارتفاع یک گره ناهمسانی ادغام دو فرزندش است.'),
                (88.13, 93.96, 'یک برش افقی یک افراز می\u200cدهد.'),
                (94.07, 99.66, 'برش پایین\u200cتر خوشه\u200cهای بیشتر و کوچک\u200cتر می\u200cدهد.')
            ],
        },
        {
            "id": 'linkage', "start": 99.9, "end": 131.6,
            "slide": ['Linkage criteria', 'Single, complete, group average'],
            "cues": [
                (100.15, 106.24, 'پیوند تک از کمترین ناهمسانی بین\u200cخوشه\u200cای استفاده می\u200cکند.'),
                (106.37, 112.58, 'پیوند کامل از بیشترین ناهمسانی استفاده می\u200cکند.'),
                (112.71, 118.92, 'پیوند میانگین گروهی میانگین همهٔ ناهمسانی\u200cها را می\u200cگیرد.'),
                (119.05, 125.26, 'پیوند تک می\u200cتواند گروه\u200cها را زنجیر کند.'),
                (125.39, 131.35, 'پیوند کامل خوشه\u200cهای فشرده را ترجیح می\u200cدهد.')
            ],
        },
        {
            "id": 'bridge', "start": 131.6, "end": 152.34,
            "slide": ['Compare linkages on one data set', 'Three groups plus a bridge'],
            "cues": [
                (131.78, 136.21, 'همان داده برای هر سه پیوند: سه گروه فشرده به\u200cعلاوهٔ یک پل.'),
                (136.3, 140.82, 'پیوند تک پل را زود ادغام می\u200cکند.'),
                (140.91, 145.43, 'پیوند کامل و میانگین گروهی در برابر زنجیره\u200cسازی مقاوم\u200cاند.'),
                (145.52, 152.16, 'گروه\u200cهای فشرده را جدا نگه می\u200cدارند.')
            ],
        },
        {
            "id": 'invariance', "start": 152.34, "end": 168.88,
            "slide": ['Scale invariance', 'Single and complete: yes; group average: not always'],
            "cues": [
                (152.6, 158.96, 'پیوند تک و کامل فقط به ترتیب ناهمسانی\u200cها وابسته\u200cاند.'),
                (159.09, 165.57, 'یک تبدیل یکنواخت اکید ترتیب ادغام آن\u200cها را حفظ می\u200cکند.'),
                (165.7, 168.62, 'میانگین گروهی این ویژگی را ندارد.')
            ],
        },
        {
            "id": 'macnaughton', "start": 168.88, "end": 193.98,
            "slide": ['Macnaughton-Smith divisive', 'A nested top-down split'],
            "cues": [
                (169.21, 177.25, 'الگوریتم تقسیمی مک\u200cناتن–اسمیت وابستگی به مقداردهی اولیه را حذف می\u200cکند.'),
                (177.41, 185.61, 'دورترین مشاهده را انتخاب و گروه جدید را با آن شروع می\u200cکند.'),
                (185.78, 193.65, 'نتیجه به\u200cساختار تو در تو است.')
            ],
        },
        {
            "id": 'images_intro', "start": 193.98, "end": 201.8,
            "slide": ['Applied example: images', 'Nine photographs, no labels'],
            "cues": [
                (194.14, 197.89, 'حالا یک کاربرد: نه عکس، سه گل، سه اقیانوس، سه ببر.'),
                (197.97, 201.64, 'هدف بازیابی سه گروه فقط از روی پیکسل\u200cها، بدون برچسب.')
            ],
        },
        {
            "id": 'images_features', "start": 201.8, "end": 217.54,
            "slide": ['Feature representation', 'Mean CIELAB colour per image'],
            "cues": [
                (202.01, 207.05, 'هر عکس به یک بردار ویژگی تبدیل می\u200cشود.'),
                (207.15, 212.29, 'عکس به CIELAB تبدیل می\u200cشود و بردار میانگین رنگ استفاده می\u200cشود.'),
                (212.4, 217.33, 'نام فایل\u200cها هرگز به\u200cعنوان ویژگی استفاده نمی\u200cشوند.')
            ],
        },
        {
            "id": 'images_ward', "start": 217.54, "end": 241.12,
            "slide": ['Ward dendrogram of images', 'Cut at three clusters recovers the series'],
            "cues": [
                (217.78, 223.44, 'پیوند وارد بر این نه بردار ویژگی اعمال می\u200cشود.'),
                (223.55, 229.33, 'خوشه\u200cها را بر اساس کمترین افزایش در مجموع مربعات درون\u200cخوشه\u200cای ادغام می\u200cکند.'),
                (229.45, 235.22, 'دندروگرام تاریخچهٔ ادغام\u200cها را نشان می\u200cدهد.'),
                (235.34, 240.88, 'برش در سه خوشه هر سه دسته را دقیقاً بازیابی می\u200cکند.')
            ],
        },
        {
            "id": 'tumor', "start": 241.12, "end": 263.3,
            "slide": ['Tumour microarray connection', 'Nested family when K is uncertain'],
            "cues": [
                (241.47, 249.99, 'در دادهٔ ریزآرایهٔ تومور، تعداد گروه\u200cها اغلب نامشخص است.'),
                (250.17, 258.86, 'K-means با Kهای مختلف یک خانوادهٔ تو در تو نمی\u200cدهد.'),
                (259.04, 262.95, 'دندروگرام یک خانوادهٔ تو در تو فراهم می\u200cکند.')
            ],
        },
        {
            "id": 'summary', "start": 263.3, "end": 290.6,
            "slide": ['Summary', 'N-1 merges; dendrogram; cuts choose K'],
            "cues": [
                (263.66, 272.4, 'خوشه\u200cبندی تجمعی N منهای یک ادغام انجام می\u200cدهد.'),
                (272.58, 281.5, 'دندروگرام به\u200cخاطر یکنواختی ارتفاع\u200cهای ادغام خوانا است.'),
                (281.68, 290.24, 'خوشه\u200cبندی سلسله\u200cمراتبی یک خانوادهٔ تو در تو می\u200cدهد.')
            ],
        },
    ],
}

VIDEOS = [VIDEO]
