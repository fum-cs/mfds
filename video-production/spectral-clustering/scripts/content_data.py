VIDEO = {
    "key": "video1",
    "comp": "SpFundamentals",
    "filename": "01-spectral-clustering-fa",
    "narration_slug": "01-spectral-clustering",
    "title_en": "Spectral Clustering: From Graphs to Eigenvectors",
    "title_fa": "خوشه‌بندی طیفی: از گراف تا بردارهای ویژه",
    "thumb_time": 60,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Spectral-Clustering.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Spectral-Clustering.ipynb",
    "tags": ["Spectral clustering", "Graph Laplacian", "Eigenvectors", "Normalized cut",
             "k-nearest neighbours", "Similarity graph", "Image segmentation",
             "خوشه‌بندی طیفی", "لاپلاسین گراف", "برش نرمال‌شده"],
    "objectives": [
        "Explain why centroid-based clustering can fail on non-convex structures.",
        "Represent data as a weighted similarity graph.",
        "Construct adjacency, degree and Laplacian matrices.",
        "Explain why small-eigenvalue eigenvectors reveal cluster structure.",
        "Explain why graph cuts need normalization.",
        "Derive the relaxation to an eigenvalue problem.",
        "State the Ng-Jordan-Weiss algorithm.",
        "Interpret the three-ring experiment and its embedding dimensions.",
        "Explain sensitivity to graph construction.",
        "Apply spectral clustering to image segmentation.",
    ],
    "description_en": (
        "An instructional video on spectral clustering: motivation, similarity graphs, the graph "
        "Laplacian and its quadratic form, eigenvectors and connected components, mincut and "
        "normalized cut, the relaxation to an eigenproblem, the Ng-Jordan-Weiss algorithm, the "
        "three-ring experiment, sensitivity to graph construction, and image segmentation."
    ),
    "description_fa": (
        "ویدیوی آموزشی دربارهٔ خوشه‌بندی طیفی: انگیزه، گراف‌های شباهت، لاپلاسین گراف و فرم "
        "درجه‌دوم آن، بردارهای ویژه و مؤلفه‌ها، mincut و برش نرمال‌شده، تبدیل به مسئلهٔ ویژه، "
        "الگوریتم Ng-Jordan-Weiss، آزمایش سه حلقه، حساسیت به ساخت گراف و قطعه‌بندی تصویر."
    ),
    "attribution": (
        "Course material: MFDS (Mathematical Foundations of Data Science), Department of Computer Science, "
        "Ferdowsi University of Mashhad; instructor Mahmood Amintoosi. Notebook: Spectral-Clustering.ipynb. "
        "Repository notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "Spectral clustering represents local relationships as a weighted graph and uses eigenvectors of a graph Laplacian to construct a representation in which groups can become easier to separate. In this video we build this idea from the ground up: graph construction, the Laplacian, its eigenvectors, graph cuts, the relaxation to an eigenproblem, the practical algorithm, an experiment, sensitivity, and an image application."),
        ("motivation", "K-means partitions the plane into convex cells, so it cannot recover a ring. On three concentric rings with 450 points, K-means on the raw coordinates gives an Adjusted Rand Index close to zero. More iterations or better initialization cannot fix this, because the objective itself relies on Euclidean distance. The missing ingredient is a notion of closeness that follows the data. Spectral clustering changes the representation before clustering: it builds a graph of local relationships."),
        ("graph", "Each observation becomes a vertex. Similar observations are connected by weighted edges. We consider three constructions: fully connected, epsilon-neighbourhood, and symmetric k-nearest-neighbour. In the kNN graph, an edge is kept if either endpoint considers the other among its k nearest neighbours. This union rule adapts to local density. Weights use a Gaussian similarity with scale c. Graph construction is a modelling decision, not neutral preprocessing."),
        ("laplacian", "The weighted adjacency matrix W holds the edge weights. The degree matrix G is diagonal with row sums. The unnormalized Laplacian is L equals G minus W. Because row sums of L are zero, L times the constant vector is zero. The key identity: f transpose L f equals half the sum over edges of w_ij times (f_i minus f_j)^2. This measures how much f varies across strong edges. Strongly connected vertices should receive similar values."),
        ("eigenvectors", "The Laplacian is positive semi-definite. The number of zero eigenvalues equals the number of connected components. For a connected graph, zero is simple, and the second eigenvector is the least-varying nontrivial direction. It can reveal a two-way split with a small cut. On three disconnected blobs, K-means on the three null eigenvectors recovers them exactly. Eigenvectors are defined only up to rotation, which is why we cluster rows rather than threshold one coordinate."),
        ("cuts", "A cut is the total weight of edges between two sets. Mincut is degenerate: isolating a single outlier costs almost nothing. Normalization fixes this. Volume of a set is the sum of degrees in it. Normalized cut divides the cut by the volumes of both sides, so a side is expensive to isolate only if it carries much weight. On a small graph, mincut isolates the outlier, while normalized cut prefers a balanced split."),
        ("relaxation", "We encode a two-way partition as a vector constant on each side. The Laplacian quadratic form sees only the cut. Relaxing the discrete constraint gives an eigenproblem. For ratio cut, the solution is the second eigenvector of L. For normalized cut, we get the generalized problem L f equals lambda G f, which becomes an ordinary eigenproblem for the symmetric normalized Laplacian L_sym, with f equals G inverse square root times y. The degree normalization is forced by the volume normalization, not a heuristic."),
        ("algorithm", "The Ng-Jordan-Weiss algorithm: build the weighted graph; compute the degree matrix; compute the symmetric normalized Laplacian; compute the eigenvectors for the smallest eigenvalues; form matrix Y; normalize every row of Y to unit length; run K-means on the rows; assign labels to original observations. K-means is applied to the embedding, not to the original coordinates. Unnormalized, Shi-Malik, and Ng-Jordan-Weiss variants differ in Laplacian and embedding normalization."),
        ("rings", "Return to the three rings: 450 points, 150 per ring, radii 1, 2.8 and 5, Gaussian noise 0.25, symmetric kNN with k equals 10. The graph is connected. The second and third eigenvectors are nearly piecewise constant on the rings. The spectrum shows no pronounced gap, so K cannot be read from eigenvalues alone. Using two embedding coordinates gives ARI 0.78; using three gives 1.00. The embedding dimension and the number of clusters are separate choices."),
        ("sensitivity", "The graph is the model. With k too small, the graph breaks into islands and eigenvectors describe fragments, not rings. With k too large, locality weakens and the graph becomes almost complete. The kernel scale c matters too: the useful range of k depends on c. A sensible default sets c to the median squared distance to the k-th neighbour. Graph construction, k, c, K and the number of eigenvectors are all modelling decisions."),
        ("image", "Image segmentation: each pixel becomes a vertex, with features combining position and colour. A kNN graph is built in this feature space. Spectral clustering partitions the graph into image regions. On a stained tissue micrograph, K-means on raw features scatters labels, while spectral clustering separates brown stained tissue from pale stroma. The third segment is a bright edge strip, an artifact of requesting three segments for an image with two tissues. Position encourages spatial coherence; colour distinguishes tissues."),
        ("summary", "Spectral clustering changes the representation before clustering. The pipeline is: data to similarity graph to graph Laplacian to eigenvectors to embedding to K-means. Three lessons: the graph defines similarity; the Laplacian eigenvectors expose community structure; spectral clustering can reveal non-convex clusters, but results depend on graph construction and embedding choices. Nystrom approximates large graphs; it works when the spectrum decays and fails otherwise."),
    ],
    "narration_fa": [
        ("title", "خوشه‌بندی طیفی روابط محلی را به صورت گراف وزن‌دار نمایش می‌دهد و از بردارهای ویژهٔ لاپلاسین گراف برای ساخت نمایشی استفاده می‌کند که در آن گروه‌ها آسان‌تر از هم جدا می‌شوند. در این ویدیو این ایده را از ابتدا می‌سازیم: ساخت گراف، لاپلاسین، بردارهای ویژه، برش گراف، تبدیل به مسئلهٔ ویژه، الگوریتم عملی، یک آزمایش، حساسیت و یک کاربرد تصویری."),
        ("motivation", "K-means صفحه را به سلول‌های محدب تقسیم می‌کند، پس نمی‌تواند یک حلقه را بازیابی کند. روی سه حلقهٔ هم‌مرکز با ۴۵۰ نقطه، K-means روی مختصات اولیه شاخص تعدیل‌شدهٔ رند نزدیک صفر می‌دهد. تکرار بیشتر یا مقداردهی بهتر این را درست نمی‌کند، چون خود تابع هدف به فاصلهٔ اقلیدسی تکیه دارد. عنصر گمشده نزدیکی‌ای است که از داده پیروی کند. خوشه‌بندی طیفی پیش از خوشه‌بندی، نمایش را تغییر می‌دهد: یک گراف از روابط محلی می‌سازد."),
        ("graph", "هر مشاهده یک رأس می‌شود. مشاهده‌های مشابه با یال‌های وزن‌دار به هم وصل می‌شوند. سه ساخت: کامل، ε-همسایگی و k-نزدیک‌ترین همسایهٔ متقارن. در گراف kNN، یال نگه داشته می‌شود اگر هر یک از دو سر دیگری را جزو k همسایهٔ نزدیک خود بداند. این قاعدهٔ اجتماع با چگالی محلی سازگار است. وزن‌ها از شباهت گوسی با مقیاس c استفاده می‌کنند. ساخت گراف یک تصمیم مدل‌سازی است، نه پیش‌پردازش خنثی."),
        ("laplacian", "ماتریس مجاورت وزن‌دار W وزن یال‌ها را نگه می‌دارد. ماتریس درجهٔ G قطری است با مجموع‌های سطری. لاپلاسین نرمال‌نشده L برابر G منهای W است. چون مجموع‌های سطری L صفرند، L ضرب در بردار ثابت صفر است. هویت کلیدی: f^T L f برابر نصف مجموع روی یال‌ها از w_ij ضرب در (f_i - f_j)^2 است. این میزان تغییر f روی یال‌های قوی را می‌سنجد. رأس‌های قویاً متصل باید مقادیر نزدیک بگیرند."),
        ("eigenvectors", "لاپلاسین نیمه‌معین مثبت است. تعداد مقدارهای ویژهٔ صفر برابر تعداد مؤلفه‌های همبند است. در گراف همبند، صفر ساده است و بردار ویژهٔ دوم کم‌نوسان‌ترین جهت غیرثابت است. می‌تواند یک جداسازی دودویی با برش کوچک را آشکار کند. روی سه خوشهٔ کاملاً جدا، K-means روی سه بردار ویژهٔ صفر آن‌ها را دقیقاً بازیابی می‌کند. بردارهای ویژه تا چرخش تعریف می‌شوند، به همین دلیل روی سطرها خوشه‌بندی می‌کنیم نه روی یک مختصات."),
        ("cuts", "برش مجموع وزن یال‌های بین دو مجموعه است. mincut вырожده است: جداکردن یک outlier تقریباً هیچ هزینه‌ای ندارد. نرمال‌سازی این را درست می‌کند. حجم یک مجموعه مجموع درجه‌های آن است. Ncut برش را بر حجم هر دو سو تقسیم می‌کند، پس یک سو فقط در صورتی گران جدا می‌شود که وزن زیادی حمل کند. روی یک گراف کوچک، mincut outlier را جدا می‌کند، ولی Ncut یک افراز متوازن را ترجیح می‌دهد."),
        ("relaxation", "یک افراز دودویی را با برداری که روی هر سو ثابت است کدگذاری می‌کنیم. فرم درجه‌دوم لاپلاسین فقط برش را می‌بیند. حذف قید گسسته یک مسئلهٔ ویژه می‌دهد. برای ratio cut، جواب بردار ویژهٔ دوم L است. برای Ncut، مسئلهٔ تعمیم‌یافتهٔ L f = λ G f به دست می‌آید که به یک مسئلهٔ ویژهٔ معمولی برای لاپلاسین متقارن نرمال‌شده L_sym تبدیل می‌شود، با f = G^{-1/2} y. نرمال‌سازی درجه از نرمال‌سازی حجم اجباری است، نه یک اکتشافی."),
        ("algorithm", "الگوریتم Ng–Jordan–Weiss: گراف وزن‌دار را بساز؛ ماتریس درجه را محاسبه کن؛ لاپلاسین متقارن نرمال‌شده را محاسبه کن؛ بردارهای ویژهٔ متناظر با کوچک‌ترین مقدارهای ویژه را بگیر؛ ماتریس Y را بساز؛ هر سطر Y را به طول واحد نرمال کن؛ K-means را روی سطرها اجرا کن؛ برچسب‌ها را به مشاهده‌های اصلی بده. K-means روی تعبیه اجرا می‌شود نه روی مختصات اصلی. سه گونهٔ unnormalized، Shi–Malik و Ng–Jordan–Weiss فقط در نرمال‌سازی لاپلاسین و تعبیه متفاوت‌اند."),
        ("rings", "به سه حلقهٔ هم‌مرکز بازگردیم: ۴۵۰ نقطه، ۱۵۰ در هر حلقه، شعاع‌های ۱، ۲٫۸ و ۵، نویز گوسی ۰٫۲۵، kNN متقارن با k=۱۰. گراف همبند است. بردارهای ویژهٔ دوم و سوم تقریباً روی هر حلقه قطعه‌ای ثابت‌اند. طیف شکاف مشخصی ندارد، پس K را نمی‌توان فقط از مقدارهای ویژه خواند. با دو مختصات تعبیه ARI برابر ۰٫۷۸ و با سه مختصات برابر ۱٫۰۰ می‌شود. بعد تعبیه و تعداد خوشه‌ها دو انتخاب جدا هستند."),
        ("sensitivity", "گراف خود مدل است. اگر k کوچک باشد، گراف به جزایر می‌شکند و بردارهای ویژه قطعه‌ها را توصیف می‌کنند نه حلقه‌ها. اگر k بزرگ باشد، محلی‌بودن ضعیف می‌شود و گراف تقریباً کامل می‌شود. مقیاس کرنل c هم مهم است: بازهٔ مفید k به c بستگی دارد. پیش‌فرض معقول c را برابر میانهٔ فاصلهٔ مربعی تا k-امین همسایه می‌گذارد. ساخت گراف، k، c، K و تعداد بردارهای ویژه همگی تصمیم‌های مدل‌سازی‌اند."),
        ("image", "قطعه‌بندی تصویر: هر پیکسل یک رأس است و ویژگی آن ترکیبی از مکان و رنگ است. گراف kNN در این فضای ویژگی ساخته می‌شود. خوشه‌بندی طیفی گراف را به نواحی تصویری تقسیم می‌کند. روی یک میکروگراف بافت رنگ‌آمیزی‌شده، K-means روی ویژگی‌های خام برچسب‌ها را می‌پراکند، ولی خوشه‌بندی طیفی بافت رنگ‌آمیزی‌شدهٔ قهوه‌ای را از استروما جدا می‌کند. قطعهٔ سوم یک نوار روشن در لبه است، مصنوعی ناشی از درخواست سه قطعه برای تصویری با دو بافت. مکان پیوستگی فضایی می‌دهد؛ رنگ بافت‌ها را تمایز می‌دهد."),
        ("summary", "خوشه‌بندی طیفی پیش از خوشه‌بندی، نمایش را تغییر می‌دهد. خط لوله: داده به گراف شباهت به لاپلاسین گراف به بردارهای ویژه به تعبیه به K-means. سه درس: گراف شباهت را تعریف می‌کند؛ بردارهای ویژهٔ لاپلاسین ساختار اجتماعی را آشکار می‌کنند؛ خوشه‌بندی طیفی می‌تواند خوشه‌های غیرمحدب را آشکار کند، ولی نتیجه به ساخت گراف و انتخاب تعبیه وابسته است. Nyström گراف‌های بزرگ را تقریب می‌زند؛ وقتی طیف محو می‌شود کار می‌کند و گرنه شکست می‌خورد."),
    ],
    "scenes": [
        {
            "id": 'title', "start": 0.0, "end": 24.26,
            "slide": ['Spectral Clustering: From Graphs to Eigenvectors', 'خوشه\u200cبندی طیفی: از گراف تا بردارهای ویژه'],
            "cues": [
                (1.21, 10.92, 'خوشه\u200cبندی طیفی روابط محلی را به گراف وزن\u200cدار تبدیل می\u200cکند.'),
                (11.52, 21.83, 'ایده را از ابتدا می\u200cسازیم.')
            ],
        },
        {
            "id": 'motivation', "start": 24.26, "end": 53.16,
            "slide": ['Motivation: K-means fails on rings', 'انگیزه: شکست K-means روی حلقه\u200cها'],
            "cues": [
                (24.98, 35.82, 'K-means سلول\u200cهای محدب می\u200cسازد و حلقه را نمی\u200cیابد.'),
                (36.54, 50.27, 'نمایش را پیش از خوشه\u200cبندی تغییر می\u200cدهیم.')
            ],
        },
        {
            "id": 'graph', "start": 53.16, "end": 82.22,
            "slide": ['Similarity graph construction', 'ساخت گراف شباهت'],
            "cues": [
                (53.89, 66.24, 'هر مشاهده یک رأس است و یال\u200cها شباهت را نشان می\u200cدهند.'),
                (66.96, 79.31, 'گراف kNN متقارن با قاعدهٔ اجتماع.')
            ],
        },
        {
            "id": 'laplacian', "start": 82.22, "end": 112.32,
            "slide": ['Adjacency, degree, Laplacian', 'ماتریس\u200cهای مجاورت، درجه، لاپلاسین'],
            "cues": [
                (82.97, 95.77, 'L = G - W و هویت فرم درجه\u200cدوم.'),
                (96.52, 109.31, 'رأس\u200cهای متصل باید مقادیر نزدیک بگیرند.')
            ],
        },
        {
            "id": 'eigenvectors', "start": 112.32, "end": 140.62,
            "slide": ['Eigenvectors and components', 'بردارهای ویژه و مؤلفه\u200cها'],
            "cues": [
                (113.03, 125.05, 'تعداد مقدارهای ویژهٔ صفر برابر مؤلفه\u200cهاست.'),
                (125.76, 137.79, 'بردار ویژهٔ دوم کم\u200cنوسان\u200cترین جهت است.')
            ],
        },
        {
            "id": 'cuts', "start": 140.62, "end": 167.8,
            "slide": ['Graph cuts and normalization', 'برش گراف و نرمال\u200cسازی'],
            "cues": [
                (141.3, 152.85, 'mincut حالت تهی دارد و یک outlier را جدا می\u200cکند.'),
                (153.53, 165.08, 'Ncut با حجم نرمال می\u200cکند.')
            ],
        },
        {
            "id": 'relaxation', "start": 167.8, "end": 209.3,
            "slide": ['From cuts to eigenproblem', 'از برش به مسئلهٔ ویژه'],
            "cues": [
                (168.84, 186.48, 'کدگذاری افراز و آرام\u200cسازی به مسئلهٔ ویژه.'),
                (187.51, 205.15, 'L f = λ G f و لاپلاسین متقارن نرمال\u200cشده.')
            ],
        },
        {
            "id": 'algorithm', "start": 209.3, "end": 240.8,
            "slide": ['The NJW algorithm', 'الگوریتم Ng–Jordan–Weiss'],
            "cues": [
                (210.09, 223.48, 'گراف، درجه، لاپلاسین، بردارهای ویژه، Y.'),
                (224.26, 237.65, 'نرمال\u200cسازی سطرها و K-means روی تعبیه.')
            ],
        },
        {
            "id": 'rings', "start": 240.8, "end": 271.38,
            "slide": ['Three concentric rings experiment', 'آزمایش سه حلقهٔ هم\u200cمرکز'],
            "cues": [
                (241.56, 254.56, '۴۵۰ نقطه، سه حلقه، k=10.'),
                (255.33, 268.32, 'با سه مختصات ARI برابر ۱٫۰۰ می\u200cشود.')
            ],
        },
        {
            "id": 'sensitivity', "start": 271.38, "end": 299.04,
            "slide": ['Sensitivity to graph construction', 'حساسیت به ساخت گراف'],
            "cues": [
                (272.07, 283.83, 'k کوچک جزایر می\u200cسازد؛ k بزرگ محلی\u200cبودن را می\u200cکشد.'),
                (284.52, 296.27, 'بازهٔ مفید k به c بستگی دارد.')
            ],
        },
        {
            "id": 'image', "start": 299.04, "end": 333.51,
            "slide": ['Application: image segmentation', 'کاربرد: قطعه\u200cبندی تصویر'],
            "cues": [
                (299.9, 314.55, 'هر پیکسل یک رأس؛ ویژگی مکان و رنگ.'),
                (315.41, 330.06, 'خوشه\u200cبندی طیفی بافت را از استروما جدا می\u200cکند.')
            ],
        },
        {
            "id": 'summary', "start": 333.51, "end": 362.09,
            "slide": ['Summary', 'خلاصه'],
            "cues": [
                (334.22, 346.37, 'خط لوله: داده به گراف به لاپلاسین به بردارهای ویژه به تعبیه به K-means.'),
                (347.09, 359.23, 'سه درس کلیدی.')
            ],
        },
    ],
}

VIDEOS = [VIDEO]
