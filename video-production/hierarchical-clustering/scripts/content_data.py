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
             "Complete linkage", "Group average", "Chaining effect", "Macnaughton-Smith", "SciPy linkage"],
    "objectives": [
        "Distinguish agglomerative (bottom-up) and divisive (top-down) clustering.",
        "Read a dendrogram and obtain a partition by cutting it.",
        "Define single, complete, and group-average linkage.",
        "Calculate the three linkages by hand on the six-observation example.",
        "Read the four columns of SciPy's linkage matrix.",
        "Explain the chaining effect on the bridge example.",
        "Work through the Macnaughton-Smith divisive splitting procedure.",
        "State the main advantages and limitations of hierarchical clustering.",
    ],
    "description_en": (
        "An instructional video on hierarchical clustering: agglomerative and divisive strategies, "
        "dendrograms and cuts, linkage criteria (single, complete, group average), a six-observation "
        "numerical example with SciPy linkage matrices, the chaining effect on a bridge example, "
        "Macnaughton-Smith divisive splitting, and advantages and limitations."
    ),
    "description_fa": "Hierarchical Clustering.",
    "attribution": (
        "Course material: MFDS (Mathematical Foundations of Data Science), Department of Computer Science, "
        "Ferdowsi University of Mashhad; instructor Mahmood Amintoosi. Notebook: Hierarchical-Clustering.ipynb. "
        "Repository notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "Hierarchical clustering builds a nested sequence of partitions and displays it as a dendrogram. In this video we learn how it works, how to read the tree, and how the choice of linkage changes the result."),
        ("motivation", "When the number of groups is not known in advance, a single partition can hide useful structure. Hierarchical clustering builds a nested family of partitions, so the analyst can inspect several values of K without rerunning the procedure. A dendrogram shows the whole family at once."),
        ("paradigms", "Agglomerative clustering is bottom-up. It starts with N singleton clusters and repeatedly merges the pair with the smallest inter-cluster dissimilarity. After N minus 1 merges, all observations belong to one cluster. Divisive clustering works top-down. It starts with all observations in one cluster and repeatedly splits a selected cluster into two."),
        ("section_agglomerative", ""),
        ("dendrogram", "In an agglomerative dendrogram, leaves are observations, internal nodes are merges, and the height of a node is the dissimilarity at which its two children were joined. A horizontal cut produces a partition: lower cuts give more, smaller clusters; higher cuts give fewer, larger clusters. The heights are the algorithm's decisions, not proof that the data have a true tree structure."),
        ("linkage", "Agglomerative clustering needs a rule for comparing two clusters. Single linkage uses the minimum cross-cluster dissimilarity and can chain groups through nearby points. Complete linkage uses the maximum and favours compact clusters but is sensitive to distant pairs. Group average uses the mean of all cross-cluster pairs and offers a compromise. No single rule is universally best."),
        ("linkage_pairs", "Here are two fixed clusters, G and H. Single linkage selects the closest cross-pair. Complete linkage selects the farthest cross-pair. Group average uses every cross-pair equally. The three rules therefore require different amounts of evidence before two groups are considered close."),
        ("bridge", "Here are the same two linkage rules on data with three compact groups plus a bridge joining the first two. Both panels use the same data and the same number of merges. Single linkage absorbs the bridge and merges the two connected groups. Complete linkage keeps the compact groups separate at the same stage."),
        ("sixobs", "Consider six observations on a line: A at 0, B at 1, C at 3, D at 8, E at 9, F at 15. The distance is the absolute difference. Under single linkage, the first merges are A with B and D with E at distance 1. Then C joins the A-B cluster at height 2, and the two groups merge at height 5. The final merge with F occurs at height 6."),
        ("sixobs_title_complete", ""),
        ("sixobs_complete", "Now the same six observations under complete linkage. The first two merges are again A with B and D with E at distance 1. But C joins the A-B cluster at height 3 instead of 2. The later merges also differ, and the final merge occurs at height 15."),
        ("sixobs_linkage", "For cluster A,B versus C, single linkage gives min of 3 and 2, which is 2. Complete linkage gives max of 3 and 2, which is 3. Group average gives 3 plus 2 over 2, which is 2.5. The three rules join the same clusters but at different heights."),
        ("zmatrices", "SciPy records each merge in a linkage matrix Z with four columns: first cluster index, second cluster index, merge height, and number of observations in the new cluster. Using single linkage on the same six observations, the rows are revealed one at a time and each row is matched to its merge on the number line. Original observations have indices 0 to 5; the first new cluster is 6, and each merge creates the next index."),
        ("section_divisive", ""),
        ("divisive_topdown", "Divisive clustering starts with all observations in one cluster and repeatedly splits a selected cluster into two. Agglomerative clustering does the opposite: it starts with many singleton clusters and repeatedly merges them. Both produce a nested family of partitions, but from opposite directions."),
        ("divisive_baseline", "A simple divisive strategy is to apply K-means with K equals 2 to the current cluster and split recursively. However, the result depends on the K-means initialisation at every split, different initialisations can produce different hierarchies, and split heights need not be monotone. Such a sequence may be difficult to represent as a conventional dendrogram with a consistent vertical scale."),
        ("divisive_ms", "The Macnaughton-Smith splinter-group procedure offers a deterministic alternative. Group G holds the observations still in the original cluster; group H is the new splinter group. The score s of i equals the average dissimilarity from i to the rest of G minus the average dissimilarity from i to H. A positive score means the observation is, on average, closer to H than to the rest of G."),
        ("divisive_example", "For A=0, B=0.2, C=0.4, D=5, E=5.2, F=5.4, the first splinter group is A. The scores are B 3.60, C 3.25, D minus 2.50, E minus 2.65, F minus 2.70. B moves to H, then C moves to H. The remaining scores are negative, so the procedure stops with H equals A,B,C and G equals D,E,F."),
        ("advantages", "Advantages: the number of clusters need not be specified when building the hierarchy; the dendrogram preserves nested groupings at several resolutions; many dissimilarity measures can be used; and the merge history is interpretable. Limitations: merges are greedy and irreversible; results depend on the distance measure, scaling, linkage, and outliers; single linkage can chain; complete linkage can be sensitive to distant pairs; storage is O of N squared; and a dendrogram always exists even without true hierarchical structure."),
        ("summary", "To summarise: agglomerative clustering performs N minus 1 merges bottom-up; divisive clustering repeatedly splits top-down. A linkage rule defines how observation dissimilarities become cluster dissimilarities. Single linkage can chain, complete favours compact clusters, and group average is the compromise. The linkage matrix records merges, heights, and sizes, and a dendrogram supports cuts at different resolutions."),
    ],
    "narration_fa": [],
    "scenes": [
        {
            "id": 'title', "start": 0.0, "end": 11.96, "pause_after": 1.0,
            "slide": ['Hierarchical Clustering', 'Nested partitions and dendrograms'],
            "cues": [
                (0.55, 5.48, 'Hierarchical clustering builds a nested sequence of partitions.'),
                (5.75, 10.41, 'It displays the result as a dendrogram.')
            ],
            "cues_fa": [
                (0.55, 5.48, 'خوشه\u200cبندی سلسله\u200cمراتبی دنباله\u200cای تو در تو از پارتشن\u200cها می\u200cسازد.'),
                (5.75, 10.41, 'نتیجه را به صورت دندروگرام نمایش می\u200cدهد.')
            ],
        },
        {
            "id": 'motivation', "start": 11.96, "end": 28.97, "pause_after": 0.8,
            "slide": ['Why hierarchy?', 'One partition can hide structure'],
            "cues": [
                (12.37, 20.06, 'A single partition can hide useful structure.'),
                (20.47, 27.36, 'A dendrogram shows a whole family of partitions.')
            ],
            "cues_fa": [
                (12.37, 20.06, 'یک پارتشن واحد می\u200cتواند ساختار مفید را پنهان کند.'),
                (20.47, 27.36, 'دندروگرام خانواده\u200cای کامل از پارتشن\u200cها را نشان می\u200cدهد.')
            ],
        },
        {
            "id": 'paradigms', "start": 28.97, "end": 49.98, "pause_after": 0.8,
            "slide": ['Two paradigms', 'Agglomerative vs divisive'],
            "cues": [
                (29.48, 39.08, 'Agglomerative clustering is bottom-up.'),
                (39.58, 48.17, 'Divisive clustering is top-down.')
            ],
            "cues_fa": [
                (29.48, 39.08, 'خوشه\u200cبندی تجمعی از پایین به بالاست.'),
                (39.58, 48.17, 'خوشه\u200cبندی تقسیمی از بالا به پایین است.')
            ],
        },
        {
            "id": 'section_agglomerative', "start": 49.98, "end": 52.48, "pause_after": 2.5,
            "slide": ['Agglomerative clustering', 'Bottom-up merging'],
            "cues": [

            ],
            "cues_fa": [

            ],
        },
        {
            "id": 'dendrogram', "start": 52.48, "end": 75.05, "pause_after": 0.8,
            "slide": ['Reading a dendrogram', 'Leaves, merges, heights, cuts'],
            "cues": [
                (53.02, 63.36, 'Leaves are observations; height is merge dissimilarity.'),
                (63.91, 73.16, 'A horizontal cut produces a partition.')
            ],
            "cues_fa": [
                (53.02, 63.36, 'برگ\u200cها مشاهده\u200cها هستند؛ ارتفاع ناهمسانی ادغام است.'),
                (63.91, 73.16, 'یک برش افقی یک پارتشن تولید می\u200cکند.')
            ],
        },
        {
            "id": 'linkage', "start": 75.05, "end": 97.9, "pause_after": 0.8,
            "slide": ['Linkage criteria', 'Single, complete, group average'],
            "cues": [
                (75.6, 86.07, 'Single uses the minimum cross-pair.'),
                (86.62, 95.99, 'Complete uses the maximum; average uses all pairs.')
            ],
            "cues_fa": [
                (75.6, 86.07, 'پیوند تک از کمترین جفت میان خوشه\u200cها استفاده می\u200cکند.'),
                (86.62, 95.99, 'پیوند کامل از بیشترین و میانگین گروهی از همه جفت\u200cها استفاده می\u200cکند.')
            ],
        },
        {
            "id": 'linkage_pairs', "start": 97.9, "end": 115.04, "pause_after": 0.8,
            "slide": ['Linkage on two clusters', 'Min, max, and mean'],
            "cues": [
                (98.31, 106.07, 'Single selects the closest cross-pair.'),
                (106.48, 113.42, 'Complete selects the farthest; average uses all.')
            ],
            "cues_fa": [
                (98.31, 106.07, 'پیوند تک نزدیک\u200cترین جفت میان خوشه\u200cها را انتخاب می\u200cکند.'),
                (106.48, 113.42, 'پیوند کامل دورترین جفت را انتخاب می\u200cکند؛ میانگین گروهی از همه استفاده می\u200cکند.')
            ],
        },
        {
            "id": 'bridge', "start": 115.04, "end": 132.57, "pause_after": 0.8,
            "slide": ['Chaining effect', 'Three groups plus a bridge'],
            "cues": [
                (115.46, 123.41, 'Single linkage chains through the bridge.'),
                (123.82, 130.93, 'Complete keeps groups separate.')
            ],
            "cues_fa": [
                (115.46, 123.41, 'پیوند تک از طریق پل زنجیره می\u200cسازد.'),
                (123.82, 130.93, 'پیوند کامل گروه\u200cها را جدا نگه می\u200cدارد.')
            ],
        },
        {
            "id": 'sixobs', "start": 132.57, "end": 155.79, "pause_after": 0.8,
            "slide": ['Single linkage', 'A=0 B=1 C=3 D=8 E=9 F=15'],
            "cues": [
                (133.13, 143.78, 'Six points on a line; distance is absolute difference.'),
                (144.34, 153.87, 'Single linkage merges A-B and D-E, then C at height 2.')
            ],
            "cues_fa": [
                (133.13, 143.78, 'شش نقطه روی یک خط؛ فاصله قدر مطلق تفاضل است.'),
                (144.34, 153.87, 'پیوند تک ابتدا A-B و D-E را ادغام می\u200cکند، سپس C را در ارتفاع ۲.')
            ],
        },
        {
            "id": 'sixobs_title_complete', "start": 155.79, "end": 157.79, "pause_after": 2.0,
            "slide": ['Complete linkage', 'Same six observations'],
            "cues": [

            ],
            "cues_fa": [

            ],
        },
        {
            "id": 'sixobs_complete', "start": 157.79, "end": 172.86, "pause_after": 0.8,
            "slide": ['Complete linkage', 'A=0 B=1 C=3 D=8 E=9 F=15'],
            "cues": [
                (158.15, 164.92, 'Complete linkage also starts with A-B and D-E.'),
                (165.28, 171.35, 'C joins the A-B cluster at height 3.')
            ],
            "cues_fa": [
                (158.15, 164.92, 'پیوند کامل نیز با A-B و D-E شروع می\u200cکند.'),
                (165.28, 171.35, 'C در ارتفاع ۳ به خوشه A-B می\u200cپیوندد.')
            ],
        },
        {
            "id": 'sixobs_linkage', "start": 172.86, "end": 189.48, "pause_after": 0.8,
            "slide": ['Linkage on A,B versus C', 'min=2, max=3, avg=2.5'],
            "cues": [
                (173.26, 180.77, 'Single gives 2, complete gives 3.'),
                (181.17, 187.89, 'Group average gives 2.5.')
            ],
            "cues_fa": [
                (173.26, 180.77, 'پیوند تک مقدار ۲ و پیوند کامل مقدار ۳ می\u200cدهد.'),
                (181.17, 187.89, 'میانگین گروهی مقدار ۲٫۵ می\u200cدهد.')
            ],
        },
        {
            "id": 'zmatrices', "start": 189.48, "end": 215.17, "pause_after": 0.8,
            "slide": ['SciPy linkage matrix Z', 'Four columns explained'],
            "cues": [
                (190.1, 201.92, 'Each Z row matches one merge on the line.'),
                (202.55, 213.12, 'Original indices 0 to 5; new clusters start at 6.')
            ],
            "cues_fa": [
                (190.1, 201.92, 'هر سطر Z با یک ادغام روی خط مطابقت دارد.'),
                (202.55, 213.12, 'اندیس\u200cهای اصلی ۰ تا ۵ هستند؛ خوشه\u200cهای جدید از ۶ شروع می\u200cشوند.')
            ],
        },
        {
            "id": 'section_divisive', "start": 215.17, "end": 217.67, "pause_after": 2.5,
            "slide": ['Divisive clustering', 'Top-down splitting'],
            "cues": [

            ],
            "cues_fa": [

            ],
        },
        {
            "id": 'divisive_topdown', "start": 217.67, "end": 235.25, "pause_after": 0.8,
            "slide": ['Top-down idea', 'One cluster to many'],
            "cues": [
                (218.09, 226.06, 'Divisive clustering starts with all observations in one cluster.'),
                (226.48, 233.61, 'It repeatedly splits a selected cluster into two.')
            ],
            "cues_fa": [
                (218.09, 226.06, 'خوشه\u200cبندی تقسیمی با همه مشاهده\u200cها در یک خوشه شروع می\u200cکند.'),
                (226.48, 233.61, 'به صورت تکراری یک خوشه انتخاب\u200cشده را به دو خوشه تقسیم می\u200cکند.')
            ],
        },
        {
            "id": 'divisive_baseline', "start": 235.25, "end": 258.03, "pause_after": 0.8,
            "slide": ['A simple baseline', 'K-means with K=2'],
            "cues": [
                (235.8, 246.24, 'Apply K-means with K equals 2 at each split.'),
                (246.79, 256.13, 'Initialisation and non-monotone heights limit this approach.')
            ],
            "cues_fa": [
                (235.8, 246.24, 'در هر تقسیم K-means با K برابر ۲ اعمال می\u200cشود.'),
                (246.79, 256.13, 'مقداردهی اولیه و ارتفاع\u200cهای غیر یکنواخت این روش را محدود می\u200cکنند.')
            ],
        },
        {
            "id": 'divisive_ms', "start": 258.03, "end": 280.88, "pause_after": 0.8,
            "slide": ['Macnaughton-Smith', 'Splinter-group procedure'],
            "cues": [
                (258.58, 269.05, 'G holds remaining observations; H is the splinter group.'),
                (269.6, 278.97, 'Score is average to G minus average to H.')
            ],
            "cues_fa": [
                (258.58, 269.05, 'G مشاهده\u200cهای باقی\u200cمانده را نگه می\u200cدارد؛ H گروه جداشده است.'),
                (269.6, 278.97, 'امتیاز میانگین فاصله تا G منهای میانگین فاصله تا H است.')
            ],
        },
        {
            "id": 'divisive_example', "start": 280.88, "end": 311.06, "pause_after": 0.8,
            "slide": ['Divisive split example', 'A=0 B=0.2 C=0.4 D=5 E=5.2 F=5.4'],
            "cues": [
                (281.47, 294.98, 'B and C move to H; remaining scores are negative.'),
                (295.57, 309.09, 'Final split: H equals A,B,C and G equals D,E,F.')
            ],
            "cues_fa": [
                (281.47, 294.98, 'B و C به H منتقل می\u200cشوند؛ امتیازهای باقی\u200cمانده منفی هستند.'),
                (295.57, 309.09, 'تقسیم نهایی: H برابر A,B,C و G برابر D,E,F است.')
            ],
        },
        {
            "id": 'advantages', "start": 311.06, "end": 344.44, "pause_after": 0.8,
            "slide": ['Advantages and limitations', 'Trade-offs of hierarchical clustering'],
            "cues": [
                (311.6, 327.35, 'Advantages: no K needed, nested, interpretable.'),
                (327.9, 342.56, 'Limitations: greedy, scaling, O of N squared.')
            ],
            "cues_fa": [
                (311.6, 327.35, 'مزایا: نیازی به K نیست، تو در تو، قابل تفسیر.'),
                (327.9, 342.56, 'محدودیت\u200cها: حریصانه، وابسته به مقیاس، O از N به توان ۲.')
            ],
        },
        {
            "id": 'summary', "start": 344.44, "end": 371.23, "pause_after": 1.0,
            "slide": ['Summary', 'Key ideas'],
            "cues": [
                (345.08, 357.34, 'Bottom-up merges versus top-down splits.'),
                (357.98, 368.94, 'Linkage choice changes the whole hierarchy.')
            ],
            "cues_fa": [
                (345.08, 357.34, 'ادغام\u200cهای پایین به بالا در برابر تقسیم\u200cهای بالا به پایین.'),
                (357.98, 368.94, 'انتخاب پیوند کل سلسله\u200cمراتب را تغییر می\u200cدهد.')
            ],
        },
    ],
}

VIDEOS = [VIDEO]

# build 0
