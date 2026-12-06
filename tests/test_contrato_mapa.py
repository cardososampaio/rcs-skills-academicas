"""Confere que o contrato do mapa de evidências é idêntico em todas as skills que o usam."""
import hashlib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "references/contrato-mapa-evidencias.md"
SKILLS = ("busca-academica", "fichamento-academico", "escritaacademica", "parecerista-academico")
COLUMNS = ("claim_id", "claim", "claim_kind", "scope", "source_id", "evidence_group",
           "locator", "reading_level", "relation", "limits")


class ContratoMapaTests(unittest.TestCase):
    def test_copias_identicas(self):
        digests = {s: hashlib.sha256((ROOT / "skills" / s / NAME).read_bytes()).hexdigest() for s in SKILLS}
        self.assertEqual(len(set(digests.values())), 1, digests)

    def test_contrato_lista_colunas_do_script(self):
        import sys
        sys.path.insert(0, str(ROOT / "skills" / "busca-academica" / "scripts"))
        from academic_core.evidence_map import MAP_FIELDS
        self.assertEqual(tuple(MAP_FIELDS), COLUMNS)
        text = (ROOT / "skills" / "busca-academica" / NAME).read_text(encoding="utf-8")
        positions = [text.index(f"| `{c}` |") for c in COLUMNS]
        self.assertEqual(positions, sorted(positions))

    def test_cada_skill_aponta_para_o_contrato(self):
        for s in SKILLS:
            self.assertIn("contrato-mapa-evidencias.md", (ROOT / "skills" / s / "SKILL.md").read_text(encoding="utf-8"), s)


if __name__ == "__main__":
    unittest.main()
