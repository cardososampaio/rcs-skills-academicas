"""Tests for 1.3.0 additions. Synthetic fixtures, no network."""
import json, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from academic_core.compiler import compile_concepts, LANGUAGE_MATRIX
from academic_core.sources import SearchResult
import academic_search as cli

CONCEPTS = [{"name": "democracia digital", "terms": {"pt": ["democracia digital"], "en": ["digital democracy"], "es": ["democracia digital"]}},
            {"name": "Brasil", "terms": {"pt": ["Brasil"], "en": ["Brazil"], "es": ["Brasil"]}}]

class CompilerTests(unittest.TestCase):
    def test_one_query_per_source_with_languages_joined(self):
        out = compile_concepts(CONCEPTS)
        self.assertEqual(len(out), 6)
        self.assertEqual([q["source"] for q in out],
                         ["openalex", "scielo", "doaj", "crossref", "crossref", "semantic_scholar"])
        doaj = [q for q in out if q["source"] == "doaj"][0]
        self.assertIn('title:"democracia digital"', doaj["query"])
        self.assertIn('title:"digital democracy"', doaj["query"])
        self.assertIn(" AND ", doaj["query"])
        crossref = [q for q in out if q["source"] == "crossref"]
        self.assertEqual([q["language"] for q in crossref], ["pt", "en"])
        self.assertTrue(all(any("lost" in x for x in q["translation_losses"]) for q in crossref))
        self.assertTrue(all(q["compiled_from"]["concepts"] for q in out))

    def test_language_matrix_prunes_spanish_where_declared(self):
        out = {}
        for q in compile_concepts(CONCEPTS):
            out.setdefault(q["source"], q)
        for source in ("openalex", "scielo", "doaj"):
            self.assertEqual(out[source]["languages_included"], ["pt", "en", "es"])
            self.assertEqual(out[source]["languages_pruned"], [])
        self.assertEqual(out["crossref"]["languages_included"], ["pt"])
        self.assertEqual(out["crossref"]["languages_pruned"], ["es"])
        self.assertEqual(out["semantic_scholar"]["languages_included"], ["pt", "en"])
        self.assertEqual(out["semantic_scholar"]["languages_pruned"], ["es"])
        self.assertEqual(LANGUAGE_MATRIX["crossref"], ("pt", "en"))

    def test_crossref_keeps_one_relevance_query_per_language(self):
        crossref = [q for q in compile_concepts(CONCEPTS) if q["source"] == "crossref"]
        self.assertEqual([q["query"] for q in crossref],
                         ["democracia digital Brasil", "digital democracy Brazil"])

    def test_single_language_plan_unchanged_in_shape(self):
        out = compile_concepts(CONCEPTS, sources=("doaj",), languages=("pt",))
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]["language"], "pt")
        self.assertNotIn("digital democracy", out[0]["query"])

    def test_plan_expands_concepts_and_declares_pruning(self):
        plan = cli.validate_plan({"concepts": CONCEPTS, "compile_languages": ["pt", "en"],
                                  "compile_sources": ["openalex", "scielo", "crossref"],
                                  "config": {"scielo_journals": [{"title": "Opinião Pública", "issn": "1807-0191"}]}})
        self.assertEqual(len(plan["queries"]), 4)
        self.assertEqual(len(plan["compiled_queries"]), 4)
        self.assertIn("criterion", plan["compile_pruning"])
        self.assertEqual(plan["compile_pruning"]["language_matrix"]["crossref"], ["pt", "en"])

    def test_bad_journal_issn_refused(self):
        with self.assertRaises(ValueError):
            cli.validate_plan({"queries": [{"source": "scielo", "query": "x"}],
                               "config": {"scielo_journals": [{"title": "X", "issn": "abc"}]}})

    def test_no_scielo_index_command(self):
        with self.assertRaises(SystemExit):
            cli.parser().parse_args(["scielo-index", "harvest"])

def _result(status, dois):
    return SearchResult("crossref", "q", status=status,
                        records=[{"doi": d, "title": "T " + d, "year": 2020} for d in dois])

class PruningTests(unittest.TestCase):
    def _pruning(self, enabled=True):
        state = {"records": [], "pruning_families": {}, "pruned_queries": []}
        return cli.Pruning(state, enabled), state

    def test_zero_new_after_accumulation_stops_family(self):
        pruning, state = self._pruning()
        self.assertEqual(pruning.observe("compiled:crossref", _result("ok", ["10.1/a", "10.1/b"])), 2)
        self.assertFalse(pruning.stopped("compiled:crossref"))
        self.assertEqual(pruning.observe("compiled:crossref", _result("ok", ["10.1/a", "10.1/b"])), 0)
        self.assertTrue(pruning.stopped("compiled:crossref"))
        pruning.skip("compiled:crossref", "crossref", "outra consulta")
        self.assertEqual(len(state["pruned_queries"]), 1)
        self.assertIn("zero new unique", state["pruned_queries"][0]["reason"])

    def test_first_empty_query_does_not_stop_family(self):
        pruning, _ = self._pruning()
        self.assertEqual(pruning.observe("compiled:doaj", _result("empty", [])), 0)
        self.assertFalse(pruning.stopped("compiled:doaj"))
        self.assertEqual(pruning.observe("compiled:doaj", _result("ok", ["10.1/c"])), 1)
        self.assertFalse(pruning.stopped("compiled:doaj"))

    def test_two_consecutive_zero_new_stops_family(self):
        pruning, _ = self._pruning()
        pruning.observe("fallback:x", _result("empty", []))
        pruning.observe("fallback:x", _result("empty", []))
        self.assertTrue(pruning.stopped("fallback:x"))

    def test_rate_limit_stops_family_and_layer(self):
        pruning, _ = self._pruning()
        pruning.observe("layer3:crossref", _result("rate_limited", []), stop_on_zero=False)
        self.assertTrue(pruning.stopped("layer3:crossref"))

    def test_layer_zero_new_does_not_stop_next_journal(self):
        pruning, _ = self._pruning()
        pruning.observe("layer3:doaj", _result("ok", ["10.1/a"]), stop_on_zero=False)
        pruning.observe("layer3:doaj", _result("empty", []), stop_on_zero=False)
        self.assertFalse(pruning.stopped("layer3:doaj"))

    def test_pruning_can_be_disabled(self):
        pruning, _ = self._pruning(enabled=False)
        pruning.observe("compiled:crossref", _result("rate_limited", []))
        self.assertFalse(pruning.stopped("compiled:crossref"))

    def test_title_key_deduplicates_without_doi(self):
        pruning, _ = self._pruning()
        rec = {"doi": "", "title": "Democracia Digital no Brasil", "year": 2021}
        first = SearchResult("doaj", "q", status="ok", records=[dict(rec)])
        second = SearchResult("doaj", "q", status="ok", records=[dict(rec)])
        self.assertEqual(pruning.observe("compiled:doaj", first), 1)
        self.assertEqual(pruning.observe("compiled:doaj", second), 0)
        self.assertTrue(pruning.stopped("compiled:doaj"))

if __name__ == "__main__":
    unittest.main()
