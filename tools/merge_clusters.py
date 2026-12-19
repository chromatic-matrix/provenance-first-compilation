#!/usr/bin/env python3
"""Merge cluster I-Z extractions into dataset/edges.json v0.2. GPLv3.

Genuine-edge criteria (documented in dataset/SCHEMA.md):
  An extracted field becomes an edge only when it is a typed attribution
  subject --relation--> object with a short scalar object (<=140 chars),
  an identifiable subject, and source provenance captured at record or
  parent level (otherwise the cluster extraction file is cited honestly
  as the immediate source and the anchor is left empty).

Kept as cluster data (NOT edges): keyword-mention lists, procedure steps,
inventories/censuses, counts/metadata, long prose fields, lists longer
than 12 items (e.g. purpose->stone appendix lists), positional row arrays
whose columns are not labelled, OCR queues, gaps/blockers, tool notes.

Dedupe: exact (subject, relation, object, source) duplicates are dropped,
including duplicates of existing A-H edges. The same claim from a
different source is a separate edge -- provenance is the point.
Conflicts: explicit conflict records in the extractions are carried into
conflicts[]; rival values are never collapsed.
"""
import json, pathlib, re, collections, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLUSTERS = ROOT / "dataset" / "clusters"
EDGES = ROOT / "dataset" / "edges.json"

CLUSTER_FILES = {
    "alchemy_extracted.json": "I_alchemy",
    "sound_movement_extracted.json": "I_sound_movement",
    "sound_extracted.json": "J_sound",
    "divination_crystal_extracted.json": "J_divination_crystal",
    "alphabets_runes_extracted.json": "K_alphabets_runes",
    "crystals_minerals_extracted.json": "L_crystals_minerals",
    "mythology_extracted.json": "M_mythology",
    "godwin_zohar_extracted.json": "N_godwin_zohar",
    "geomancy_extracted.json": "O_geomancy",
    "lenormand_numerology_extracted.json": "P_lenormand_numerology",
    "mmm_ferguson_bardon_extracted.json": "Q_mmm_ferguson_bardon",
    "angels_demons_grimoires_extracted.json": "R_angels_demons_grimoires",
    "witchcraft_wicca_pagan_extracted.json": "S_witchcraft_wicca_pagan",
    "chakra_yoga_meditation_extracted.json": "T_chakra_yoga_meditation",
    "hermetic_rosicrucian_theosophy_extracted.json": "U_hermetic_rosicrucian_theosophy",
    "dream_astral_lucid_extracted.json": "V_dream_astral_lucid",
    "shamanism_healing_reiki_extracted.json": "W_shamanism_healing_reiki",
    "egyptian_celtic_norse_extracted.json": "X_egyptian_celtic_norse",
    "sigil_chaos_ceremonial_extracted.json": "Y_sigil_chaos_ceremonial",
    "iching_tao_extracted.json": "Z_iching_tao",
}

SUBJECT_KEYS = ["stone", "figure", "planet", "chakra", "body", "finger",
                "deity", "stage", "substance", "vowel", "element", "color",
                "name", "title", "purpose", "system", "scheme"]
# fields that are never correspondence edges
DENY = {
    "id", "index", "order", "ordinal", "pos", "count", "counts", "bytes",
    "chars", "pages", "lines", "words", "file", "source", "source_file",
    "sources", "location", "page", "anchor", "provenance", "epistemic",
    "epistemic_tag", "epistemic_tags", "tags", "tag", "scheme", "system",
    "tradition", "tradition_attribution", "type", "category", "kind",
    "cluster", "date", "generated", "method", "note", "notes",
    "description", "detail", "safety", "warning", "verification",
    "headword", "entry_chars_segment", "conversion_page", "pronunciation",
    "drive_id", "drive_file_id", "drive_name", "url", "name", "title",
    "category_keywords", "domain_keywords", "domain_keywords_mention",
    "keywords", "purpose_keywords", "color_keywords", "steps", "schema",
    "procedure_schema", "textile", "textile_relevance",
    "textile_app_relevance", "app_rule", "seal_present",
    "seal_or_sigil_present", "appearance", "rarity", "powers", "energy",
    "stones_text", "crystals", "contents", "contents_schema",
    "alphabetical_order_anomaly_possible_subentry", "subentry_suspect",
    "record_type", "epistemic_tags", "meaning_schema_by_source",
    "claim", "claims", "mechanism", "rule", "rules", "label",
    "detail_paraphrase", "rule_paraphrase", "definition",
    "definition_schema", "stance", "efficacy", "claimed_function",
    "memory_cue", "complement_note", "count_note", "ocr_note",
    "edition_note", "anomaly", "duplication", "coverage_estimate",
    "stadhagaldr_posture", "galdr_chant", "magical_domain", "meaning",
    "where", "corroborating_source", "corroborating_location",
    "search_pattern", "unique_titles_after_dedupe_approx",
    "index_matches", "book_format_matches", "record_count", "extends",
    "bounded_healing_note", "scope", "topics", "modern_name", "line",
    "use_labels", "labels", "king_wen_number", "user_frequency_set_preserved_not_endorsed",
    "modern_title_mcelroy",
    "gloss", "nature", "attribute",
}
DENY_SUFFIX = ("_count", "_counts", "_hits", "_matches", "_total",
               "_bytes", "_chars", "_pages", "_lines", "_words",
               "_mentioned", "_context", "_schema", "_note", "_notes")
# subtrees that are census/metadata/procedure, never edges
SKIP_KEYS = {
    "sources", "sources_mined", "sources_accessed", "sources_read",
    "sources_blocked", "stats", "counts", "counts_by_category",
    "record_counts_by_type", "parse_counts", "index_counts",
    "corpus_counts", "corpus_scan", "index_search", "epistemic_legend",
    "epistemic_tags_legend", "gaps", "gaps_blockers", "blockers",
    "blockers_and_gaps", "blockers_ocr_queue", "ocr_queue",
    "tool_implications", "textile_tool_implications", "textile_implications",
    "tools_fed", "inventory", "sampled_volumes", "excluded_by_name_only",
    "structure_toc_book_pages", "section_counts_computational",
    "fulcanelli_motif_counts_computational", "operations_frequency",
    "sources_downloaded_md",
}
# list-valued fields allowed to expand into one edge per item (cap 12)
LIST_OK = {
    "alternate_names", "deities", "meanings", "colors", "elements",
    "animals", "plants", "objects_symbols", "celestial", "herbs",
    "purposes", "themes", "stones", "directions", "qualities", "levels", "planes", "stages", "types",
    "techniques", "positions", "gates_named_in_text", "systems_named",
    "chakras", "planets", "zodiac", "alternative_stones",
}
MAX_OBJ = 140
MAX_LIST = 12
DRIVE_ID = re.compile(r"\b[A-Za-z0-9_-]{25,}\b")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

CANON = [
    ("EMPIRICAL", "EMPIRICAL / CHEMISTRY & PHYSICS"),
    ("COMPUTATIONAL", "COMPUTATIONAL / MATH & GEOMETRY"),
    ("MATHEMATICAL", "COMPUTATIONAL / MATH & GEOMETRY"),
    ("HISTORICAL", "HISTORICAL / PRIMARY LINEAGE"),
    ("SYMBOLIC", "SYMBOLIC / INTERPRETIVE"),
    ("RITUAL", "RITUAL / PRACTICE"),
    ("SPECULATIVE", "SPECULATIVE / EXPERIMENTAL"),
]
COMPUTED_FIELDS = {"audible_hz", "period_days", "octave_doublings",
                   "cents_from_note", "king_wen_number", "line_count_yang",
                   "value", "gematria_value", "number"}


def norm_epistemic(raw, field=None):
    if raw:
        text = " ".join(raw) if isinstance(raw, list) else str(raw)
        up = text.upper()
        found = []
        for key, canon in CANON:
            if key in up and canon not in found:
                found.append(canon)
        if found:
            return " + ".join(found)
    if field in ("color", "colors", "composition", "mohs", "hardness",
                 "geology_empirical", "associated_metal"):
        return ("EMPIRICAL / CHEMISTRY & PHYSICS "
                "(untagged in extraction; source-cited)")
    if field in COMPUTED_FIELDS:
        return ("COMPUTATIONAL / MATH & GEOMETRY "
                "(untagged in extraction; source-cited)")
    return "SYMBOLIC / INTERPRETIVE (untagged in extraction; source-cited)"


def clean_source(s):
    s = str(s).strip()
    s = re.sub(r"\.md(\.md)?$", "", s)
    return s[:220]


class Merger:
    def __init__(self, existing):
        self.edges = []
        self.conflicts = []
        self.seen = set()
        for e in existing:
            self.seen.add(self.key(e["subject"], e["relation"],
                                   e["object"], e["source"]))
        self.stats = collections.Counter()
        self.per_cluster = collections.Counter()
        self.conflict_seen = set()

    @staticmethod
    def key(subject, relation, obj, source):
        return (str(subject).strip().lower(), str(relation).strip().lower(),
                str(obj).strip().lower(), str(source).strip().lower())

    def emit(self, cluster, subject, relation, obj, ctx, field=None):
        if subject is None or obj is None or isinstance(obj, bool):
            self.stats["skipped_non_scalar"] += 1
            return
        obj_s = str(obj).strip()
        subj_s = str(subject).strip()
        if not obj_s or not subj_s or len(obj_s) > MAX_OBJ or len(subj_s) > 120:
            self.stats["skipped_long_or_empty"] += 1
            return
        if subj_s.lower() == obj_s.lower():
            self.stats["skipped_self_loop"] += 1
            return
        if "http" in obj_s or EMAIL.search(obj_s) or EMAIL.search(subj_s):
            self.stats["skipped_sensitive_pattern"] += 1
            return
        source = ctx.get("source") or (
            f"cluster {cluster} extraction "
            f"({ctx['file']}); per-record source not captured")
        k = self.key(subj_s, relation, obj_s, source)
        if k in self.seen:
            self.stats["duplicates_skipped"] += 1
            return
        self.seen.add(k)
        edge = {
            "subject": subj_s,
            "relation": relation,
            "object": obj_s,
            "source": clean_source(source),
            "anchor": str(ctx.get("anchor") or "")[:160],
            "tradition": str(ctx.get("tradition") or "")[:160],
            "epistemic": norm_epistemic(ctx.get("epistemic"), field or relation),
            "cluster": cluster,
        }
        if ctx.get("tradition"):
            edge["variant_group"] = f"{subj_s}:{relation}"
        self.edges.append(edge)
        self.per_cluster[cluster] += 1

    def add_conflict(self, cluster, rec):
        if isinstance(rec, str):
            rec = {"note": rec}
        if not isinstance(rec, dict):
            return
        clean = {}
        for k, v in rec.items():
            if k in ("drive_id", "drive_file_id"):
                continue
            clean[k] = v
        out = {"cluster": cluster}
        out["field"] = str(clean.pop("field", None) or clean.pop("topic", None)
                           or clean.pop("name", None) or "unspecified")[:160]
        if clean:
            out["detail"] = clean
        sig = json.dumps(out, sort_keys=True, ensure_ascii=False)
        if sig in self.conflict_seen:
            self.stats["conflict_duplicates_skipped"] += 1
            return
        self.conflict_seen.add(sig)
        self.conflicts.append(out)

    def ctx_from(self, node, ctx):
        c = dict(ctx)
        for k in ("source", "source_file"):
            if isinstance(node.get(k), str) and len(node[k]) < 300:
                c["source"] = node[k]
        for k in ("location", "page", "anchor"):
            if node.get(k) not in (None, ""):
                c["anchor"] = f"{k} {node[k]}" if k == "page" else str(node[k])
        if isinstance(node.get("provenance"), str):
            c["anchor"] = node["provenance"][:160]
        elif isinstance(node.get("provenance"), dict):
            p = node["provenance"]
            bits = [f"{kk} {vv}" for kk, vv in p.items()
                    if kk in ("page", "line")]
            if bits:
                c["anchor"] = ", ".join(bits)
        for k in ("scheme", "system", "tradition", "tradition_attribution"):
            if isinstance(node.get(k), str) and len(node[k]) < 160:
                c["tradition"] = node[k]
        for k in ("epistemic", "epistemic_tag", "epistemic_tags", "tags", "tag"):
            v = node.get(k)
            if isinstance(v, str) or (isinstance(v, list)
                                      and all(isinstance(i, str) for i in v)):
                c["epistemic"] = v
        return c

    def subject_of(self, node):
        if node.get("king_wen_number") and node.get("modern_name"):
            return f"Hexagram {node['king_wen_number']}", "modern_name"
        if node.get("n") and node.get("modern_title_mcelroy"):
            return f"Hexagram {node['n']}", "n"
        for k in SUBJECT_KEYS:
            v = node.get(k)
            if isinstance(v, str) and v.strip() and len(v) <= 120:
                return v, k
        return None, None

    def walk(self, node, cluster, ctx, path=(), subject=None):
        if isinstance(node, list):
            for item in node:
                self.walk(item, cluster, ctx, path, subject)
            return
        if not isinstance(node, dict):
            return
        # conflict records are first-class, not edges
        if (node.get("type") == "conflict" or node.get("category") == "conflict"
                or node.get("kind") == "conflict"):
            self.add_conflict(cluster, node)
            return
        ctx = self.ctx_from(node, ctx)
        subj, subj_key = self.subject_of(node)
        if subj is None:
            subj = subject
        for k, v in node.items():
            if k in SKIP_KEYS or k in ("drive_id", "drive_file_id"):
                continue
            if "conflict" in k:
                if isinstance(v, list):
                    for rec in v:
                        self.add_conflict(cluster, rec)
                elif isinstance(v, (dict, str)):
                    self.add_conflict(cluster, v)
                continue
            if k == subj_key or k in DENY or k.endswith(DENY_SUFFIX):
                # still recurse into nested record containers
                if isinstance(v, (dict, list)) and k in (
                        "fields", "attributes", "data", "associated"):
                    self.walk(v, cluster, ctx, path + (k,), subj)
                continue
            if k == "source" and isinstance(v, dict):
                if isinstance(v.get("title"), str):
                    ctx["source"] = v["title"]
                continue
            if isinstance(v, dict):
                # kinship-style {relation, target} handled in list below;
                # nested attribution dict (greer_art, fields, attributes...)
                sub_ctx = self.ctx_from(v, ctx)
                if k in ("fields", "attributes", "data", "associated"):
                    self.walk_fields(v, cluster, ctx, subj,
                                     prefix="associated_" if k == "associated" else "")
                elif "relation" in v and "target" in v:
                    self.emit(cluster, subj, v["relation"], v["target"], sub_ctx)
                else:
                    # mapping dict: key -> scalar attribution, or nested records
                    self.walk_mapping(v, cluster, sub_ctx, path + (k,), subj, k)
            elif isinstance(v, list):
                if v and all(isinstance(i, dict) for i in v):
                    for item in v:
                        if "relation" in item and "target" in item:
                            self.emit(cluster, subj, item["relation"],
                                      item["target"], self.ctx_from(item, ctx))
                        else:
                            self.walk(item, cluster, ctx, path + (k,), subj)
                elif k == "stones" and "purpose" in node:
                    self.stats["skipped_purpose_stone_list"] += 1
                    continue
                elif k in LIST_OK and subj:
                    if len(v) > MAX_LIST:
                        self.stats["skipped_long_list"] += 1
                        continue
                    for item in v:
                        if isinstance(item, (str, int, float)):
                            self.emit(cluster, subj, k, item, ctx, k)
                else:
                    self.stats["skipped_list_field"] += 1
            elif isinstance(v, (str, int, float)) and subj and path:
                self.emit(cluster, subj, k, v, ctx, k)

    def walk_fields(self, node, cluster, ctx, subject, prefix=""):
        if not subject:
            return
        for k, v in node.items():
            if k in DENY or k.endswith(DENY_SUFFIX):
                continue
            rel = prefix + k + ("_mention" if prefix else "")
            if isinstance(v, dict):
                # e.g. meaning_schema_by_source already denied; other nested
                for kk, vv in v.items():
                    if isinstance(vv, (str, int, float)):
                        self.emit(cluster, subject, f"{rel}_{kk}", vv, ctx, k)
            elif isinstance(v, list):
                if len(v) > MAX_LIST:
                    self.stats["skipped_long_list"] += 1
                    continue
                if k in LIST_OK or prefix:
                    for item in v:
                        if isinstance(item, (str, int, float)):
                            self.emit(cluster, subject, rel, item, ctx, k)
                else:
                    self.stats["skipped_list_field"] += 1
            elif isinstance(v, (str, int, float)):
                self.emit(cluster, subject, rel, v, ctx, k)

    # nested attribution dicts under a subject record: fields are edges,
    # container name is the tradition (geomancy figure -> greer_art {...})
    ATTRIBUTION_CONTAINERS = {
        "greer_art", "webster", "farrell", "agrippa", "cluster_J",
        "cremonensis", "fields", "attributes", "data",
    }
    # section dicts: recurse, never emit key-as-subject mapping edges
    SECTION_KEYS = {
        "lenormand", "numerology", "palmistry", "godwin", "zohar",
        "fulcanelli_waite", "systems", "tables", "spagyric_plant_schema",
        "metal_planet_mordant", "twelve_keys_basil_valentine",
        "french_distillation_1651", "empirical_acoustics",
        "pythagorean_ratios", "mantra_timing", "tony_authored_schemas",
        "keplerian_sonification", "man_myth_magic", "ferguson_ogham",
        "bardon_cipher_alphabet", "agrippa_triplicity_schemes",
        "bindrune_rules", "structure", "classification_schema",
    }

    def walk_mapping(self, node, cluster, ctx, path, subject, parent_key):
        vals = list(node.values())
        # attribution sub-dict under a known subject
        if subject and parent_key in self.ATTRIBUTION_CONTAINERS:
            trad = dict(ctx)
            if parent_key not in ("fields", "attributes", "data"):
                trad["tradition"] = parent_key
            for kk, vv in node.items():
                if kk in DENY or kk.endswith(DENY_SUFFIX) or "conflict" in kk:
                    continue
                if isinstance(vv, (str, int, float)):
                    self.emit(cluster, subject, kk, vv, trad, kk)
                elif isinstance(vv, list) and kk in LIST_OK and len(vv) <= MAX_LIST:
                    for item in vv:
                        if isinstance(item, (str, int, float)):
                            self.emit(cluster, subject, kk, item, trad, kk)
            return
        # section / record-container dict: recurse into values
        has_records = any(
            isinstance(v, list) and v and all(isinstance(i, dict) for i in v)
            for v in vals)
        has_subdicts = any(isinstance(v, dict) for v in vals)
        if parent_key in self.SECTION_KEYS or has_records or (
                has_subdicts and not all(
                    isinstance(v, dict) for v in vals)):
            for kk, vv in node.items():
                if kk in SKIP_KEYS or kk in ("drive_id", "drive_file_id"):
                    continue
                if "conflict" in kk:
                    recs = vv if isinstance(vv, list) else [vv]
                    for rec in recs:
                        self.add_conflict(cluster, rec)
                    continue
                if isinstance(vv, dict):
                    self.walk_mapping(vv, cluster, self.ctx_from(vv, ctx),
                                      path + (kk,), subject, kk) \
                        if kk not in ("fields", "attributes", "data") \
                        else self.walk_fields(vv, cluster, ctx, subject)
                elif isinstance(vv, list):
                    self.walk(vv, cluster, ctx, path + (kk,), subject)
                elif subject and kk not in DENY and not kk.endswith(DENY_SUFFIX):
                    self.emit(cluster, subject, kk, vv, ctx, kk)
            return
        if vals and all(isinstance(v, dict) for v in vals):
            # dict of records (bagua_trigrams, elder_futhark, systems...)
            for kk, vv in node.items():
                self.walk(vv, cluster, ctx, path + (kk,), subject)
            return
        # scalar mapping: subject=key, relation=parent_key
        if parent_key.endswith(DENY_SUFFIX) or parent_key in DENY:
            return
        for kk, vv in node.items():
            if kk in DENY or kk.endswith(DENY_SUFFIX) or "conflict" in kk:
                continue
            if isinstance(vv, (str, int, float)):
                if parent_key == "table" and kk.isdigit():
                    continue
                self.emit(cluster, kk, parent_key, vv, ctx, parent_key)
            elif isinstance(vv, list) and parent_key == "table" and kk.isdigit():
                for letter in vv:
                    if isinstance(letter, str):
                        self.emit(cluster, letter, "numerology_value", kk, ctx)
            elif isinstance(vv, list) and parent_key in LIST_OK and len(vv) <= MAX_LIST:
                for item in vv:
                    if isinstance(item, (str, int, float)):
                        self.emit(cluster, kk, parent_key, item, ctx, parent_key)


def main():
    data = json.loads(EDGES.read_text())
    if data.get("version") != "0.1.0":
        print(f"refusing: edges.json version is {data.get('version')}, "
              "expected 0.1.0 base (merge is not idempotent by design)")
        return 1
    existing = data["edges"]
    merger = Merger(existing)
    for fname, cluster in CLUSTER_FILES.items():
        doc = json.loads((CLUSTERS / fname).read_text())
        merger.walk(doc, cluster, {"file": fname})
    edges = existing + merger.edges
    for i, e in enumerate(edges, 1):
        e2 = {"id": f"E{i:04d}"}
        e2.update({k: v for k, v in e.items() if k != "id"})
        edges[i - 1] = e2
    conflicts = data["conflicts"] + merger.conflicts
    out = {
        "name": data["name"],
        "version": "0.2.0",
        "generated": "2026-12-19",
        "license": data["license"],
        "core_rule": data["core_rule"],
        "edge_count": len(edges),
        "counts_by_cluster": dict(sorted(
            collections.Counter(e["cluster"] for e in edges).items())),
        "counts_by_epistemic": dict(sorted(
            collections.Counter(e["epistemic"] for e in edges).items())),
        "conflict_count": len(conflicts),
        "merge_note": (
            "v0.2.0 merges clusters I-Z genuine correspondence edges into "
            "v0.1.0 (A-H). Non-edge structured records (keyword mentions, "
            "procedures, inventories, long prose, long lists) remain in "
            "dataset/clusters/*. See tools/merge_clusters.py criteria."),
        "edges": edges,
        "conflicts": conflicts,
    }
    EDGES.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(f"base edges {len(existing)} + new {len(merger.edges)} "
          f"= {len(edges)}")
    print(f"conflicts {len(data['conflicts'])} + {len(merger.conflicts)} "
          f"= {len(conflicts)}")
    print("new per cluster:", dict(sorted(merger.per_cluster.items())))
    print("stats:", dict(merger.stats))
    return 0


if __name__ == "__main__":
    sys.exit(main())
