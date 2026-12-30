import json, os
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "remotion", "data")
NINE = os.path.join(DATA, "nine_images.json")
OUT = os.path.join(DATA, "nine_tree.json")

with open(NINE) as f:
    nd = json.load(f)

names = nd["names"]
images = nd["images"]
agg_stages = nd["agg_stages"]
div_stages = nd["div_stages"]
agg_merges = nd["agg_merges"]

N = len(names)

# ---------- Agglomerative ----------
# Build membership sets per cluster id
members = {i: {i} for i in range(N)}
new_id = N
# map new cluster id from agg_merges order
merge_list = []
for m in agg_merges:
    a, b = m["a"], m["b"]
    members[new_id] = members[a] | members[b]
    merge_list.append({"a": a, "b": b, "h": m["height"], "new": new_id,
                      "members": sorted(members[new_id])})
    new_id += 1

# leaf order via scipy dendrogram
import numpy as np
from scipy.cluster.hierarchy import dendrogram
Z = np.array([[m["a"], m["b"], m["h"], len(members[m["new"]])] for m in merge_list])
dd = dendrogram(Z, no_plot=True)
leaf_order = [int(x) for x in dd["ivl"]]  # leaf original indices in left-to-right order

pos_in_order = {leaf: i for i, leaf in enumerate(leaf_order)}

def cluster_x(mset):
    return sum(pos_in_order[i] for i in mset) / len(mset)

# x position in leaf units (0..N-1); will scale in UI
agg_merges_out = []
for m in merge_list:
    a, b = m["a"], m["b"]
    ma = members[a]; mb = members[b]
    agg_merges_out.append({
        "a": a, "b": b, "new": m["new"],
        "h": m["h"],
        "x": cluster_x(members[m["new"]]),
        "left_x": cluster_x(ma),
        "right_x": cluster_x(mb),
        "left_cluster": a,
        "right_cluster": b,
        "left_is_leaf": a < N,
        "right_is_leaf": b < N,
    })

# ---------- Divisive ----------
# Infer split tree from div_stages partitions.
def partition_sets(stage_labels):
    groups = defaultdict(list)
    for i, lab in enumerate(stage_labels):
        groups[lab].append(i)
    return [frozenset(v) for v in groups.values()]

stage_partitions = [partition_sets(s) for s in div_stages]

# Build tree: node = frozenset members. root = all.
# For each transition, find parent set that split into children.
children_map = {}  # parent frozenset -> list of child frozensets
node_split_stage = {}  # node -> stage index when it was created? root 0
# We'll track nodes created.
all_nodes = set()
root = frozenset(range(N))
all_nodes.add(root)
node_split_stage[root] = 0
node_children = {root: None}  # to be filled

# For each stage transition t (1..8), find splits.
for t in range(1, len(div_stages)):
    prev_sets = stage_partitions[t-1]
    curr_sets = stage_partitions[t]
    # map each curr set to its parent: the prev set that contains it
    for cs in curr_sets:
        # find parent prev set containing cs
        parent = None
        for ps in prev_sets:
            if cs.issubset(ps) and cs != ps:
                parent = ps
                break
        if parent is None:
            continue
        # record split if not already
        if parent not in children_map:
            children_map[parent] = []
        if cs not in children_map[parent]:
            children_map[parent].append(cs)
        all_nodes.add(cs)
        if cs not in node_split_stage:
            node_split_stage[cs] = t

# Some parents may split into >2? In our data binary. Ensure children grouped: a parent should have its children list complete.
# Build node_children dict with all children for each parent.
node_children = {}
for parent, chs in children_map.items():
    # unique
    uniq = []
    seen = set()
    for c in chs:
        if c not in seen:
            seen.add(c)
            uniq.append(c)
    node_children[parent] = uniq

# Need assign split_stage for internal nodes: when parent splits. For a child node, its creation stage = node_split_stage[child].
# For leaf nodes (singletons), creation stage as above.

# Build tree recursively for layout: leaves order from DFS of node_children following children order.
# Determine children order maybe by min member.
def dfs_order(node):
    if len(node) == 1:
        return [next(iter(node))]
    # internal: sort children by min member
    chs = sorted(node_children.get(node, []), key=lambda c: min(c))
    out = []
    for c in chs:
        out.extend(dfs_order(c))
    return out

div_leaf_order = dfs_order(root)
div_pos = {leaf: i for i, leaf in enumerate(div_leaf_order)}

def div_cluster_x(mset):
    return sum(div_pos[i] for i in mset) / len(mset)

# Compute depth of each node.
def depth(node, d=0):
    return d

node_depth = {}
def assign_depth(node, d):
    node_depth[node] = d
    for c in node_children.get(node, []):
        assign_depth(c, d+1)
assign_depth(root, 0)

max_depth = max(node_depth.values())

# Build node list for output.
# We'll output nodes with:
# - id (index in list)
# - members
# - children indices
# - depth
# - split_stage (creation stage for node; root 0)
# - x (in leaf units)
# - is_leaf

# Map node -> index
node_index = {}
nodes_out = []

def build(node):
    if node in node_index:
        return node_index[node]
    idx = len(nodes_out)
    node_index[node] = idx
    chs = node_children.get(node, [])
    child_indices = [build(c) for c in chs] if chs else []
    nodes_out.append({
        "members": sorted(node),
        "children": child_indices,
        "depth": node_depth[node],
        "split_stage": node_split_stage.get(node, 0),
        "x": div_cluster_x(node),
        "is_leaf": len(node) == 1,
    })
    return idx

root_idx = build(root)

# For each node, creation stage of its children? We need know when node splits: parent's split stage for children = node_split_stage[child]. Already in child node split_stage.
# Node itself becomes "split" at? A node splits at the stage equal to its children's split_stage (min). We'll compute split_stage_of_node = min(child split_stage) if children else None.
for n in nodes_out:
    # placeholder
    pass
for i, n in enumerate(nodes_out):
    # find children
    chs = n["children"]
    if chs:
        n["splits_at"] = min(nodes_out[c]["split_stage"] for c in chs)
    else:
        n["splits_at"] = None

out = {
    "names": names,
    "images": images,
    "agg": {
        "leaf_order": leaf_order,
        "merges": agg_merges_out,
        "n": N,
    },
    "div": {
        "leaf_order": div_leaf_order,
        "nodes": nodes_out,
        "root": root_idx,
        "n": N,
        "max_depth": max_depth,
    }
}

with open(OUT, "w") as f:
    json.dump(out, f, indent=2)
print("wrote", OUT)
print("agg leaves", leaf_order)
print("div leaves", div_leaf_order)
print("div nodes", len(nodes_out), "max_depth", max_depth)
