import os, json
import numpy as np

PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(PROJ, "remotion", "data", "kmeans_demo.json")

def run_kmeans(pts, init, max_iter=20):
    pts = np.asarray(pts, float)
    cen = np.asarray(init, float).copy()
    history = []
    for it in range(max_iter):
        assign = np.argmin(np.abs(pts[:,None]-cen[None,:]), axis=1)
        history.append({"centroids": [float(c) for c in cen], "assign": [int(a) for a in assign]})
        new_cen = cen.copy()
        for k in range(len(cen)):
            m = assign==k
            if m.sum()>0:
                new_cen[k] = pts[m].mean()
        if np.allclose(new_cen, cen):
            assign = np.argmin(np.abs(pts[:,None]-new_cen[None,:]), axis=1)
            history.append({"centroids": [float(c) for c in new_cen], "assign": [int(a) for a in assign]})
            break
        cen = new_cen
    return history

pts = list(range(11))
initA = [0.0, 2.0]
initB = [4.0, 6.0]
histA = run_kmeans(pts, initA)
histB = run_kmeans(pts, initB)

data = {
    "points": pts,
    "initA": {"centroids": initA, "history": histA},
    "initB": {"centroids": initB, "history": histB},
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT,"w") as f:
    json.dump(data, f, indent=1)
print("wrote", OUT)
print("A iters", len(histA), "final assign", histA[-1]["assign"])
print("B iters", len(histB), "final assign", histB[-1]["assign"])