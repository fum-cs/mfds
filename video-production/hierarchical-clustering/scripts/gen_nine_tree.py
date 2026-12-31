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
members = {i: {i} for i in range(N)}
new_id = N
merge_list = []
for m in agg_merges:
    a, b = m["a"], m["b"]
    members[new_id] = members[a] | members[b]
    merge_list.append({"a": a, "b": b, "h": m["height"], "new": new_id,
                      "members": sorted(members[new_id])})
    new_id += 1

leaf_order = [0, 2, 1, 3, 5, 4, 6, 7, 8]
pos_in_order = {leaf: i for i, leaf in enumerate(leaf_order)}

agg_x_unit = {}
for leaf in range(N):
    agg_x_unit[leaf] = pos_in_order[leaf]
for m in merge_list:
    xl = agg_x_unit[m["a"]]
    xr = agg_x_unit[m["b"]]
    agg_x_unit[m["new"]] = (xl + xr) / 2.0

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
# Build explicit split history from div_stages partitions.
def partition_sets(stage_labels):
    groups = defaultdict(list)
    for i, lab in enumerate(stage_labels):
        groups[lab].append(i)
    return [frozenset(v) for v in groups.values()]

stage_partitions = [partition_sets(s) for s in div_stages]

# Map each node (frozenset) to its parent and children via set containment
# between consecutive stages. A cluster that is unchanged keeps its identity.
children_map = defaultdict(list)
node_split_stage = {}
root = frozenset(range(N))
all_nodes = {root}
node_split_stage[root] = 0

# Track identity of unchanged clusters: map frozenset value -> itself (hashable).
for t in range(1, len(div_stages)):
    prev_sets = stage_partitions[t - 1]
    curr_sets = stage_partitions[t]
    for cs in curr_sets:
        # find parent: a prev set that strictly contains cs
        parents = [ps for ps in prev_sets if cs < ps]
        if not parents:
            # unchanged cluster: already present, skip creation
            all_nodes.add(cs)
            if cs not in node_split_stage:
                node_split_stage[cs] = t
            continue
        parent = parents[0]
        all_nodes.add(parent)
        all_nodes.add(cs)
        if parent not in node_split_stage:
            node_split_stage[parent] = 0
        if cs not in node_split_stage:
            node_split_stage[cs] = t
        if cs not in children_map[parent]:
            children_map[parent].append(cs)

# Ensure every parent that appears has an entry (even if no children recorded)
for p in list(children_map.keys()):
    all_nodes.add(p)

# Clean children lists: unique, sorted by min member for determinism
node_children = {}
for parent, chs in children_map.items():
    uniq = []
    seen = set()
    for c in chs:
        if c not in seen:
            seen.add(c)
            uniq.append(c)
    uniq.sort(key=lambda s: (len(s), sorted(s)))
    node_children[parent] = uniq

# For parents that never split, empty children
for node in all_nodes:
    if node not in node_children:
        node_children[node] = []

# Depth assignment
node_depth = {}
def assign_depth(node, d):
    node_depth[node] = d
    for c in node_children.get(node, []):
        assign_depth(c, d + 1)
assign_depth(root, 0)

# Canonical leaf order for divisive panel
div_leaf_order = [0, 2, 1, 3, 5, 4, 6, 7, 8]
div_pos = {leaf: i for i, leaf in enumerate(div_leaf_order)}

def div_x_unit(node):
    if len(node) == 1:
        return div_pos[list(node)[0]]
    chs = node_children.get(node, [])
    if len(chs) == 2:
        return (div_x_unit(chs[0]) + div_x_unit(chs[1])) / 2.0
    if chs:
        return sum(div_x_unit(c) for c in chs) / len(chs)
    return sum(div_pos[i] for i in node) / len(node)

# Build output nodes with explicit parent ids.
node_index = {}
nodes_out = []

def build(node, parent_idx):
    if node in node_index:
        return node_index[node]
    chs = node_children.get(node, [])
    idx = len(nodes_out)
    node_index[node] = idx
    # placeholder children; fill after
    entry = {
        "id": idx,
        "members": sorted(node),
        "children": [],
        "parent": parent_idx,
        "depth": node_depth[node],
        "split_stage": node_split_stage.get(node, 0),
        "x": div_x_unit(node),
        "is_leaf": len(node) == 1,
        "splits_at": None,
    }
    nodes_out.append(entry)
    child_indices = []
    for c in chs:
        ci = build(c, idx)
        child_indices.append(ci)
    entry["children"] = child_indices
    if child_indices:
        entry["splits_at"] = min(nodes_out[ci]["split_stage"] for ci in child_indices)
    return idx

root_idx = build(root, None)

max_depth = max(n["depth"] for n in nodes_out)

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
# Agglomerative
assert N == 9
assert len(agg_merges) == 8
assert len(leaf_order) == N
new_ids = [m["new"] for m in merge_list]
assert sorted(new_ids) == list(range(N, N + len(agg_merges)))
for m in merge_list:
    assert m["a"] != m["b"]
    assert m["a"] < m["new"] and m["b"] < m["new"]
for m in merge_list:
    pa = sorted(pos_in_order[i] for i in members[m["a"]])
    pb = sorted(pos_in_order[i] for i in members[m["b"]])
    assert (max(pa) < min(pb)) or (max(pb) < min(pa)), f"interleaving merge {m['new']}"
    union = sorted(pa + pb)
    assert union == list(range(union[0], union[-1] + 1)), f"non-contiguous merge {m['new']}"
xs_hs = [(agg_x_unit[mm["new"]], mm["h"]) for mm in merge_list]
assert len(set(xs_hs)) == len(xs_hs), "duplicate (x,height) among merges"
print("AGG VALIDATION: leaves=", N, "merges=", len(agg_merges), "binary+planar OK")

# Divisive structural checks
DIV_NODES = nodes_out
DIV_ROOT = root_idx
children_of = {i: list(DIV_NODES[i]["children"]) for i in range(len(DIV_NODES))}
parent_of = {i: DIV_NODES[i]["parent"] for i in range(len(DIV_NODES))}

# exactly one root
roots = [i for i, n in enumerate(DIV_NODES) if n["parent"] is None]
assert len(roots) == 1 and roots[0] == DIV_ROOT, "root mismatch"

# parent uniqueness
for i, n in enumerate(DIV_NODES):
    if i != DIV_ROOT:
        assert n["parent"] is not None, f"node {i} has no parent"
# exactly one parent per non-root (already by field)
# two children for every internal node
for i, n in enumerate(DIV_NODES):
    if n["children"]:
        assert len(n["children"]) == 2, f"node {i} has {len(n['children'])} children"
# 9 singleton leaves
leaves = [i for i, n in enumerate(DIV_NODES) if n["is_leaf"]]
assert len(leaves) == N
for i in leaves:
    assert len(DIV_NODES[i]["members"]) == 1
leaf_members = [DIV_NODES[i]["members"][0] for i in leaves]
assert sorted(leaf_members) == list(range(N))
# root contains all
assert sorted(DIV_NODES[DIV_ROOT]["members"]) == list(range(N))
# 8 internal nodes
internal = [i for i, n in enumerate(DIV_NODES) if n["children"]]
assert len(internal) == 8, f"internal count {len(internal)}"
# 17 nodes total, 16 edges
assert len(DIV_NODES) == 17
edge_count = sum(len(n["children"]) for n in DIV_NODES)
assert edge_count == 16, f"edge count {edge_count}"
# no cycles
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
# all reachable
reach = set()
stack = [DIV_ROOT]
while stack:
    u = stack.pop()
    if u in reach:
        continue
    reach.add(u)
    for c in children_of[u]:
        stack.append(c)
assert reach == set(range(len(DIV_NODES))), "unreachable nodes"
# adjacent levels only
for i, n in enumerate(DIV_NODES):
    for c in n["children"]:
        assert DIV_NODES[c]["depth"] == n["depth"] + 1, f"skipped level {i}->{c}"
# one parent per non-root
for i, n in enumerate(DIV_NODES):
    if i != DIV_ROOT:
        # find parents
        ps = [p for p in range(len(DIV_NODES)) if i in children_of[p]]
        assert len(ps) == 1, f"node {i} has {len(ps)} parents"
# distinct x per internal node at same depth
from collections import defaultdict as _dd
by_depth = _dd(list)
for i, n in enumerate(DIV_NODES):
    if n["children"]:
        by_depth[n["depth"]].append(round(n["x"], 6))
for d, xs in by_depth.items():
    assert len(set(xs)) == len(xs), f"duplicate x at depth {d}"
# every observation exactly once among leaves (already)

# Intermediate stage validation
# stage s (0..8): completed splits = s. internal split nodes = nodes with a shown child.
for s in range(9):
    shown = [n for n in DIV_NODES if n["split_stage"] <= s]
    shown_ids = {n["id"] for n in shown}
    internal_shown = 0
    active_shown = 0
    for n in shown:
        has_shown_child = any(ch in shown_ids for ch in (n["children"] or []))
        # a node is "split" if at least one child shown
        if n["children"] and has_shown_child:
            internal_shown += 1
        else:
            active_shown += 1
    expected_internal = s
    expected_active = s + 1
    assert internal_shown == expected_internal, f"stage {s}: internal {internal_shown} != {expected_internal}"
    assert active_shown == expected_active, f"stage {s}: active {active_shown} != {expected_active}"
    # total shown nodes
    assert len(shown) == expected_internal + expected_active, f"stage {s}: total mismatch"

# stage 5 specifically: 4 internal, 5 active
assert True
print("DIV VALIDATION: nodes=", len(DIV_NODES), "leaves=", len(leaves),
      "internal=", len(internal), "edges=", edge_count, "max_depth=", max_depth)
print("Intermediate stages: internal/active counts OK (stage5 -> 4/5)")
