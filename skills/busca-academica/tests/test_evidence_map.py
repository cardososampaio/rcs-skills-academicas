"""Evidence map contract checks. All records and claims are synthetic fixtures."""
import csv
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from academic_core.model import canonical
from academic_core.exports import export_all
from academic_core.evidence_map import MAP_FIELDS, MAP_FILE, validate_map
from audit_delivery import audit


def record(**extra):
    return canonical({"title": "Fixture sintética " + extra.pop("suffix", "A"), "authors": [{"given": "Ana", "family": "Silva"}],
                      "year": 2025, "document_type": "article", "language": "pt", "container_title": "Veículo sintético",
                      "url": "https://example.org/synthetic", "sources": ["synthetic"], **extra})


def row(**extra):
    base = dict.fromkeys(MAP_FIELDS, "")
    base.update(claim_id="A1", claim="Afirmação sintética", claim_kind="observacao", scope="Escopo sintético",
                reading_level="full_text", relation="apoia", locator="Seção 4, tabela 2")
    base.update(extra)
    return base


class EvidenceMapTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.a = record(suffix="A", reading_level="full_text", selection="included")
        self.b = record(suffix="B", reading_level="abstract", selection="included", doi="10.0000/sintetico.b")
        self.out = record(suffix="C", reading_level="full_text", selection="outside_scope", doi="10.0000/sintetico.c")
        self.records = [self.a, self.b, self.out]
        export_all(self.records, self.root, {}, {})

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rows):
        with (self.root / MAP_FILE).open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=MAP_FIELDS)
            writer.writeheader()
            writer.writerows(rows)

    def check(self, rows, require=False):
        self.write(rows)
        return validate_map(self.root / MAP_FILE, self.records, require)

    def test_export_creates_header_only_template_without_overwriting(self):
        self.assertEqual((self.root / MAP_FILE).read_text(encoding="utf-8-sig").strip(), ",".join(MAP_FIELDS))
        self.write([row(source_id=self.a["record_id"])])
        export_all(self.records, self.root, {}, {})
        self.assertIn("Afirmação sintética", (self.root / MAP_FILE).read_text(encoding="utf-8-sig"))

    def test_valid_map_passes_and_counts_independent_support(self):
        errors, warnings, stats = self.check([
            row(source_id=self.a["record_id"], evidence_group="estudo-1"),
            row(source_id=self.b["record_id"], reading_level="abstract", evidence_group="estudo-1", locator="Resumo"),
            row(claim_id="A2", claim="Outra afirmação", relation="sem_fonte", reading_level="", locator=""),
        ])
        self.assertEqual(errors, [])
        self.assertEqual(stats["independent_support"]["A1"], 1)
        self.assertEqual(stats["claims_unresolved"], 1)
        self.assertIn("evidence_map_claim_unresolved A2", warnings)

    def test_metadata_or_unavailable_cannot_support_or_contradict(self):
        for level in ("metadata", "unavailable"):
            for relation in ("apoia", "contradiz"):
                errors, _, _ = self.check([row(source_id=self.a["record_id"], reading_level=level, relation=relation)])
                self.assertTrue(any(f"evidence_map_{level}_cannot_{relation}" in e for e in errors), errors)
        errors, _, _ = self.check([row(source_id=self.a["record_id"], reading_level="metadata", relation="insuficiente", locator="")])
        self.assertEqual(errors, [])

    def test_unknown_source_and_missing_locator_are_errors(self):
        errors, _, _ = self.check([row(source_id="R0000000000000000")])
        self.assertTrue(any("evidence_map_unknown_source" in e for e in errors))
        errors, _, _ = self.check([row(source_id=self.a["record_id"], locator="")])
        self.assertTrue(any("evidence_map_missing_locator" in e for e in errors))

    def test_out_of_scope_record_cannot_be_evidence(self):
        errors, _, _ = self.check([row(source_id=self.out["record_id"])])
        self.assertTrue(any("evidence_map_out_of_scope_record_as_evidence" in e for e in errors))

    def test_invalid_values_and_inconsistent_claim_text(self):
        errors, _, _ = self.check([row(source_id=self.a["record_id"], relation="sustenta", claim_kind="achado")])
        self.assertTrue(any("evidence_map_invalid_relation" in e for e in errors))
        errors, _, _ = self.check([row(source_id=self.a["record_id"]), row(source_id=self.b["record_id"], claim="Texto alterado", reading_level="abstract")])
        self.assertTrue(any("evidence_map_claim_text_differs" in e for e in errors))
        errors, _, _ = self.check([row(relation="sem_fonte", source_id=self.a["record_id"])])
        self.assertTrue(any("evidence_map_sem_fonte_with_source" in e for e in errors))

    def test_contested_claim_and_reading_level_warning(self):
        errors, warnings, stats = self.check([
            row(source_id=self.a["record_id"]),
            row(source_id=self.b["record_id"], relation="contradiz", reading_level="full_text"),
        ])
        self.assertEqual(errors, [])
        self.assertEqual(stats["claims_contested"], 1)
        self.assertTrue(any("evidence_map_reading_level_differs_from_record" in w for w in warnings))

    def test_header_mismatch_is_rejected(self):
        (self.root / MAP_FILE).write_text("afirmacao,fonte\n", encoding="utf-8")
        errors, _, _ = validate_map(self.root / MAP_FILE, self.records)
        self.assertEqual(errors, ["evidence_map_header_mismatch"])

    def test_audit_simple_mode_accepts_empty_map_and_deep_requires_claims(self):
        self.assertTrue(audit(self.root)["ok"])
        (self.root / MAP_FILE).unlink()
        self.assertTrue(audit(self.root)["ok"])
        self.assertIn("missing_file " + MAP_FILE, audit(self.root, mode="deep")["errors"])

    def test_audit_reports_map_errors(self):
        self.write([row(source_id=self.a["record_id"], reading_level="metadata")])
        result = audit(self.root)
        self.assertFalse(result["ok"])
        self.assertIn("evidence_map", result["stats"])


if __name__ == "__main__":
    unittest.main()
