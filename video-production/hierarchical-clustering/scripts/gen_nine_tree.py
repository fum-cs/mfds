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

# Canonical leaf order for both panels (intentional, planar dendrogram):
# flower1, flower3, flower2, ocean1, ocean3, ocean2, tiger1, tiger2, tiger3
leaf_order = [0, 2, 1, 3, 5, 4, 6, 7, 8]

pos_in_order = {leaf: i for i, leaf in enumerate(leaf_order)}

# Recursive, topology-aware horizontal layout for the agglomerative tree.
# x is in leaf units. Leaves take their canonical slot; internal nodes sit
# midway between their two children. Children leaf-sets must be disjoint.
agg_x_unit = {}
for leaf in range(N):
    agg_x_unit[leaf] = pos_in_order[leaf]
for m in merge_list:
    xl = agg_x_unit[m["a"]]
    xr = agg_x_unit[m["b"]]
    agg_x_unit[m["new"]] = (xl + xr) / 2.0

# x position in leaf units (0..N-1); will scale in UI
agg_merges_out = []
for m in merge_list:
    a, b = m["a"], m["b"]
    ma = members[a]; mb = members[b]
    agg_merges_out.append({
        "a": a, "b": b, "new": m["new"],
        "h": m["h"],
        "x": agg_x_unit[m["new"]],
        "left_x": agg_x_unit[a],
        "right_x": agg_x_unit[b],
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
# Same canonical leaf order in the divisive panel.
div_leaf_order = [0, 2, 1, 3, 5, 4, 6, 7, 8]
div_pos = {leaf: i for i, leaf in enumerate(div_leaf_order)}

def div_leaf_unit(leaf):
    return div_pos[leaf]

def div_x_unit(node):
    # topology-aware: leaves take canonical slot; internal node midway between children
    if len(node) == 1:
        return div_pos[list(node)[0]]
    chs = node_children.get(node, [])
    if len(chs) == 2:
        return (div_x_unit(chs[0]) + div_x_unit(chs[1])) / 2.0
    # fallback: mean of members (should not happen)
    return sum(div_pos[i] for i in node) / len(node)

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
    chs = node_children.get(node, [])
    child_indices = [build(c) for c in chs] if chs else []
    idx = len(nodes_out)
    node_index[node] = idx
    nodes_out.append({
        "members": sorted(node),
        "children": child_indices,
        "depth": node_depth[node],
        "split_stage": node_split_stage.get(node, 0),
        "x": div_x_unit(node),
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

# ---------- Validation ----------
# Agglomerative: 9 leaves, 8 binary merges
assert N == 9
assert len(agg_merges) == 8
assert len(leaf_order) == N
new_ids = [m["new"] for m in merge_list]
assert sorted(new_ids) == list(range(N, N + len(agg_merges)))
for m in merge_list:
    assert m["a"] != m["b"]
    assert m["a"] < m["new"] and m["b"] < m["new"]
# leaf sets of the two children must be disjoint, non-interleaving intervals
for m in merge_list:
    pa = sorted(pos_in_order[i] for i in members[m["a"]])
    pb = sorted(pos_in_order[i] for i in members[m["b"]])
    assert (max(pa) < min(pb)) or (max(pb) < min(pa)), f"interleaving merge {m['new']}"
    union = sorted(pa + pb)
    assert union == list(range(union[0], union[-1] + 1)), f"non-contiguous merge {m['new']}"
# distinct internal nodes at same height/level? check distinct x among merges at same parent depth not needed; check no two merges share identical (x,h)
xs_hs = [(round(mm["x"] if False else agg_x_unit[mm["new"]], 6), mm["h"]) for mm in merge_list]
assert len(set(xs_hs)) == len(xs_hs), "duplicate (x,height) among merges"
print("AGG VALIDATION: leaves=", N, "merges=", len(agg_merges), "binary+planar OK")

# Divisive: structural checks
DIV_NODES = nodes_out
DIV_ROOT = root_idx
children_of = {i: list(DIV_NODES[i]["children"]) for i in range(len(DIV_NODES))}
parent_of = {i: None for i in range(len(DIV_NODES))}
for i, n in enumerate(DIV_NODES):
    for c in n["children"]:
        assert parent_of[c] is None, "multiple parents"
        parent_of[c] = i
visited = set()
def dfs_cycle(u, stack):
    if u in stack:
        return True
    if u in visited:
        return False
    visited.add(u)
    stack.add(u)
    for c in children_of[u]:
        if dfs_cycle(c, stack):
            return True
    stack.discard(u)
    return False
assert not dfs_cycle(DIV_ROOT, set()), "cycle detected"
for i, n in enumerate(DIV_NODES):
    if n["children"]:
        assert len(n["children"]) == 2, f"node {i} has {len(n['children'])} children"
leaves = [i for i, n in enumerate(DIV_NODES) if n["is_leaf"]]
assert len(leaves) == N
leaf_members = []
for i in leaves:
    assert len(DIV_NODES[i]["members"]) == 1
    leaf_members.append(DIV_NODES[i]["members"][0])
assert sorted(leaf_members) == list(range(N))
assert sorted(DIV_NODES[DIV_ROOT]["members"]) == list(range(N))
for i, n in enumerate(DIV_NODES):
    for c in n["children"]:
        assert DIV_NODES[c]["depth"] == n["depth"] + 1, f"skipped level {i}->{c}"
reach = set()
stack = [DIV_ROOT]
while stack:
    u = stack.pop()
    if u in reach: continue
    reach.add(u)
    for c in children_of[u]:
        stack.append(c)
assert reach == set(range(len(DIV_NODES))), "unreachable nodes"
# vertical spacing consistency: one levelH per depth
max_depth = max(n["depth"] for n in DIV_NODES)
for d in range(max_depth + 1):
    nodes_at = [n for n in DIV_NODES if n["depth"] == d]
    assert nodes_at, f"no nodes at depth {d}"
# distinct internal nodes at same depth do not share the same x
from collections import defaultdict as _dd
by_depth = _dd(set)
for i, n in enumerate(DIV_NODES):
    if n["children"]:
        by_depth[n["depth"]].add(round(n["x"], 6))
for d, xs in by_depth.items():
    assert len(xs) == len([n for n in DIV_NODES if n["depth"] == d and n["children"]]), f"duplicate x at depth {d}"
print("DIV VALIDATION: nodes=", len(DIV_NODES), "leaves=", len(leaves), "max_depth=", max_depth, "binary/cycle/depth/x OK")
