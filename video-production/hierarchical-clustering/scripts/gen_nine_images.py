import os, sys, json, shutil
import numpy as np
from PIL import Image
from skimage.color import rgb2lab
from scipy.spatial.distance import pdist, squareform
from scipy.cluster.hierarchy import linkage, leaves_list

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
IMAGES_SRC = "/data/git/fum-cs/mfds/notebooks/high-dimensional-spaces/images"
PUBLIC_IMG = os.path.join(PROJ, "public", "images")
DATA_OUT = os.path.join(PROJ, "remotion", "data", "nine_images.json")

BINS = 8
RANGES = [(0, 100), (-128, 128), (-128, 128)]

NAMES = ["flower1","flower2","flower3","ocean1","ocean2","ocean3","tiger1","tiger2","tiger3"]

def colour_histogram(img):
    lab = rgb2lab(img / 255.0)
    parts = [np.histogram(lab[..., ch], bins=BINS, range=RANGES[ch])[0] for ch in range(3)]
    h = np.concatenate(parts).astype(float)
    return h / h.sum()

def avg_to(group, i, D):
    others = [j for j in group if j != i]
    return float(D[i, others].mean()) if others else 0.0

def ms_split(members, D):
    members = list(members)
    if len(members) < 2:
        return members, []
    first = max(members, key=lambda i: avg_to(members, i, D))
    G = [i for i in members if i != first]
    H = [first]
    while len(G) > 1:
        scores = {i: avg_to(G, i, D) - D[i, H].mean() for i in G}
        best = max(scores, key=scores.get)
        if scores[best] <= 0:
            break
        G.remove(best)
        H.append(best)
    return G, H

def divisive_sequence(D, n):
    groups = [list(range(n))]
    stages = [ [0]*n ]  # stage 0: all in cluster 0
    # label mapping: assign cluster ids
    def labels_from_groups(groups):
        lab = [0]*n
        for k,g in enumerate(groups):
            for i in g:
                lab[i]=k
        return lab
    # We'll record after each split
    cur_groups = [list(range(n))]
    all_stages = [labels_from_groups(cur_groups)]
    while len(cur_groups) < n:
        # choose cluster with largest max pairwise dist
        idx = max(range(len(cur_groups)), key=lambda k: D[np.ix_(cur_groups[k], cur_groups[k])].max() if len(cur_groups[k])>1 else -1)
        biggest = cur_groups.pop(idx)
        A,B = ms_split(biggest, D)
        cur_groups.extend([g for g in (A,B) if g])
        all_stages.append(labels_from_groups(cur_groups))
    return all_stages

def agg_sequence(Z, n):
    # build cluster membership per merge using union-find
    parent = list(range(2*n-1))
    members = {i:[i] for i in range(n)}
    # labels at stage k = after k merges
    stages = []
    # stage 0: singletons
    labels = list(range(n))
    stages.append(list(labels))
    # union-find cluster id assignment
    # We'll track current clusters as sets; cluster id = min member? Use incremental ids n..n+merges-1
    clusters = {i:{i} for i in range(n)}  # id -> set of obs
    obs_cluster = list(range(n))  # obs -> cluster id
    next_id = n
    for m in range(n-1):
        # Z row m: clusters a,b merge
        a = int(Z[m,0]); b=int(Z[m,1])
        # find current cluster ids containing a,b? Z uses original indices for leaves and new ids for clusters.
        # Map: cluster id in Z terms: leaves 0..n-1, new clusters n.. 
        # We need to map Z ids to our cluster ids. Simpler: recompute using scipy fcluster at n-m-1 clusters.
        pass
    # Use fcluster approach
    from scipy.cluster.hierarchy import fcluster
    stages = []
    for k in range(n):  # k merges done -> n-k clusters
        ncl = n - k
        if ncl < 1: ncl = 1
        labs = fcluster(Z, t=ncl, criterion='maxclust')
        stages.append([int(x-1) for x in labs])  # 0-based
    # remap labels for color consistency across stages (greedy by overlap)
    # Convert to consistent ids
    consistent = [None]*n
    # stage 0 identity
    # We'll remap each stage to previous by majority
    remapped = [list(stages[0])]
    for s in range(1, n):
        prev = remapped[-1]
        cur = stages[s]
        # map each current label to a previous label (or new)
        mapping = {}
        for cl in set(cur):
            members = [i for i in range(n) if cur[i]==cl]
            # find prev label with max overlap
            best=None; bestov=-1
            for pcl in set(prev):
                ov = sum(1 for i in members if prev[i]==pcl)
                if ov>bestov:
                    bestov=ov; best=pcl
            mapping[cl]=best if bestov>0 else max(prev+[0])+1
        remapped.append([mapping[x] for x in cur])
    return remapped

def main():
    os.makedirs(PUBLIC_IMG, exist_ok=True)
    os.makedirs(os.path.dirname(DATA_OUT), exist_ok=True)
    # copy images
    for name in NAMES:
        shutil.copy(os.path.join(IMAGES_SRC, name+".jpg"), os.path.join(PUBLIC_IMG, name+".jpg"))
    imgs = [np.asarray(Image.open(os.path.join(IMAGES_SRC, name+".jpg"))) for name in NAMES]
    X = np.array([colour_histogram(im) for im in imgs])
    D = squareform(pdist(X, metric='euclidean'))
    Z = linkage(X, method='average')
    agg_stages = agg_sequence(Z, len(NAMES))
    div_stages = divisive_sequence(D, len(NAMES))
    # merge info for agg
    agg_merges = []
    for m in range(len(NAMES)-1):
        agg_merges.append({"a": int(Z[m,0]), "b": int(Z[m,1]), "height": float(Z[m,2])})
    data = {
        "names": NAMES,
        "images": [f"images/{n}.jpg" for n in NAMES],
        "agg_stages": agg_stages,
        "div_stages": div_stages,
        "agg_merges": agg_merges,
    }
    with open(DATA_OUT, "w") as f:
        json.dump(data, f, indent=1)
    print("wrote", DATA_OUT)
    print("agg stages", len(agg_stages), "div stages", len(div_stages))

if __name__ == "__main__":
    main()
