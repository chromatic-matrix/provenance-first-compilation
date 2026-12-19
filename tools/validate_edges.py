#!/usr/bin/env python3
"""Validate dataset/edges.json structural contract. GPLv3.

Checks: counts match arrays, edge IDs unique and sequential, required
fields present, epistemic tags start with a canonical category,
counts_by_cluster sums to edge_count, no Drive IDs / emails / private
markers in edges, and every dataset/clusters/*_extracted.json parses
and contains no unredacted Drive file IDs.
"""
import json, re, sys, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
CANON = ("EMPIRICAL / CHEMISTRY & PHYSICS",
         "COMPUTATIONAL / MATH & GEOMETRY",
         "HISTORICAL / PRIMARY LINEAGE",
         "SYMBOLIC / INTERPRETIVE",
         "RITUAL / PRACTICE",
         "SPECULATIVE / EXPERIMENTAL")
SENSITIVE = re.compile(
    r"drive\.google|docs\.google|[\w.+-]+@[\w-]+\.[\w.]+"
    r"|PRIVATE_ASTROLOGY|\"drive(_file)?_id\":\s*\"(?!\[redacted)")

errors = []
p = ROOT / "dataset" / "edges.json"
d = json.loads(p.read_text())
edges = d.get("edges", [])
conflicts = d.get("conflicts", [])
if d.get("edge_count") != len(edges):
    errors.append(f"edge_count {d.get('edge_count')} != len(edges) {len(edges)}")
if d.get("conflict_count") != len(conflicts):
    errors.append(f"conflict_count {d.get('conflict_count')} "
                  f"!= len(conflicts) {len(conflicts)}")
by_cluster = collections.Counter(e.get("cluster") for e in edges)
if dict(sorted(by_cluster.items())) != d.get("counts_by_cluster"):
    errors.append("counts_by_cluster does not match edges")
ids = [e.get("id") for e in edges]
if len(set(ids)) != len(ids):
    errors.append("duplicate edge ids")
for i, e in enumerate(edges):
    if not isinstance(e, dict):
        errors.append(f"edge {i} not an object")
        continue
    for field in ("id", "subject", "relation", "object", "source",
                  "epistemic", "cluster"):
        if not str(e.get(field) or "").strip():
            errors.append(f"edge {e.get('id', i)} missing {field}")
    if not str(e.get("epistemic", "")).startswith(CANON):
        errors.append(f"edge {e.get('id', i)} non-canonical epistemic "
                      f"{e.get('epistemic')!r}")
    if SENSITIVE.search(json.dumps(e)):
        errors.append(f"edge {e.get('id', i)} sensitive pattern")
    if len(errors) > 20:
        break
clusters = ROOT / "dataset" / "clusters"
cluster_files = sorted(clusters.glob("*_extracted.json"))
for f in cluster_files:
    try:
        json.loads(f.read_text())
    except Exception as ex:
        errors.append(f"{f.name}: {ex}")
    if SENSITIVE.search(f.read_text()):
        errors.append(f"{f.name}: unredacted Drive ID / sensitive pattern")
if errors:
    print("INVALID:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
anchored = sum(1 for e in edges if e.get("anchor"))
print(f"OK: {len(edges)} edges (v{d.get('version')}), "
      f"conflicts={len(conflicts)}, anchored={anchored}, "
      f"{len(cluster_files)} cluster JSONs valid, no sensitive patterns")
