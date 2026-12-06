"""Evidence map contract: one row per claim and source.

The agent writes the rows. This module only creates the empty template and
checks structural rules that can be verified without reading the sources.
It never decides whether a source really supports a claim.
"""
from __future__ import annotations

import csv
from pathlib import Path

MAP_FILE = "mapa_evidencias.csv"
MAP_FIELDS = ["claim_id", "claim", "claim_kind", "scope", "source_id", "evidence_group",
              "locator", "reading_level", "relation", "limits"]
CLAIM_KINDS = {"observacao", "inferencia", "hipotese"}
RELATIONS = {"apoia", "contradiz", "insuficiente", "sem_fonte"}
READING_LEVELS = {"metadata", "abstract", "partial_text", "full_text", "unavailable"}
# Levels that identify a document but never support or contradict its content.
NON_EVIDENTIAL = {"metadata", "unavailable"}
DECISIVE = {"apoia", "contradiz"}
NOT_EVIDENCE_SELECTION = {"outside_scope", "excluded"}


def write_template(out):
    """Create the header-only map, never overwriting rows already written."""
    path = Path(out) / MAP_FILE
    if not path.exists():
        with path.open("w", encoding="utf-8-sig", newline="") as handle:
            csv.DictWriter(handle, fieldnames=MAP_FIELDS).writeheader()
    return path


def read_map(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        header = reader.fieldnames or []
        rows = [{k: (v or "").strip() for k, v in row.items() if k is not None} for row in reader]
    return header, rows


def validate_map(path, records, require_claims=False):
    """Return (errors, warnings, stats) for the evidence map at ``path``."""
    errors, warnings = [], []
    header, rows = read_map(path)
    if header != MAP_FIELDS:
        return ["evidence_map_header_mismatch"], warnings, {}
    by_id = {r["record_id"]: r for r in records}
    claims = {}
    for number, row in enumerate(rows, start=2):
        where = f" line {number}"
        cid = row["claim_id"]
        if not cid or not row["claim"]:
            errors.append("evidence_map_missing_claim" + where)
            continue
        if cid in claims and claims[cid]["claim"] != row["claim"]:
            errors.append("evidence_map_claim_text_differs " + cid + where)
        claim = claims.setdefault(cid, {"claim": row["claim"], "relations": {}, "groups": set()})
        if row["claim_kind"] not in CLAIM_KINDS:
            errors.append("evidence_map_invalid_claim_kind " + cid + where)
        relation = row["relation"]
        if relation not in RELATIONS:
            errors.append("evidence_map_invalid_relation " + cid + where)
            continue
        claim["relations"][relation] = claim["relations"].get(relation, 0) + 1
        source = row["source_id"]
        if relation == "sem_fonte":
            if source:
                errors.append("evidence_map_sem_fonte_with_source " + cid + where)
            continue
        if not source:
            errors.append("evidence_map_missing_source " + cid + where)
            continue
        record = by_id.get(source)
        if record is None:
            errors.append("evidence_map_unknown_source " + source + where)
            continue
        level = row["reading_level"]
        if level not in READING_LEVELS:
            errors.append("evidence_map_invalid_reading_level " + cid + where)
            continue
        if relation in DECISIVE:
            if level in NON_EVIDENTIAL:
                errors.append(f"evidence_map_{level}_cannot_{relation} {cid} {source}{where}")
            if not row["locator"]:
                errors.append("evidence_map_missing_locator " + cid + where)
            if record.get("selection") in NOT_EVIDENCE_SELECTION:
                errors.append("evidence_map_out_of_scope_record_as_evidence " + source + where)
            if relation == "apoia":
                claim["groups"].add(row["evidence_group"] or source)
        record_level = record.get("reading_level") or "metadata"
        if level != record_level:
            warnings.append(f"evidence_map_reading_level_differs_from_record {source} {level}!={record_level}")
    if require_claims and not claims:
        errors.append("empty_evidence_map")
    unresolved = [cid for cid, c in claims.items() if not (DECISIVE & set(c["relations"]))]
    contested = [cid for cid, c in claims.items() if {"apoia", "contradiz"} <= set(c["relations"])]
    for cid in unresolved:
        warnings.append("evidence_map_claim_unresolved " + cid)
    stats = {"claims": len(claims), "map_rows": len(rows), "claims_unresolved": len(unresolved),
             "claims_contested": len(contested),
             "independent_support": {cid: len(c["groups"]) for cid, c in claims.items()}}
    return errors, warnings, stats
