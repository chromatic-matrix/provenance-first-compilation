#!/usr/bin/env python3
"""Validate dataset/edges.json structural contract. GPLv3."""
import json, sys, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "dataset" / "edges.json"
d = json.loads(p.read_text())
errors = []
edges = d.get("edges", [])
if d.get("edge_count") != len(edges):
    errors.append(f"edge_count {d.get('edge_count')} != len(edges) {len(edges)}")
for i, e in enumerate(edges):
    if not isinstance(e, dict):
        errors.append(f"edge {i} not an object"); continue
    if not (e.get("source") or e.get("provenance") or e.get("anchor")):
        errors.append(f"edge {i} missing provenance")
    if len(errors) > 20: break
clusters = pathlib.Path(__file__).resolve().parent.parent / "dataset" / "clusters"
for f in sorted(clusters.glob("*_extracted.json")):
    try: json.loads(f.read_text())
    except Exception as ex: errors.append(f"{f.name}: {ex}")
if errors:
    print("INVALID:"); [print(" -", e) for e in errors]; sys.exit(1)
print(f"OK: {len(edges)} edges, conflicts={d.get('conflict_count')}, cluster JSONs valid")
