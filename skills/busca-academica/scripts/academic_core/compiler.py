"""Compile multilingual concept blocks into source-specific queries, declaring losses.

Pruning (1.3.0): one compiled query per source where the source accepts a
boolean or fielded expression, with the concept blocks and the languages
the source actually indexes joined in a single expression, instead of one
query per source and language. Crossref accepts no expression, only
relevance text, and joining languages there cost one pertinent record in
the 2026-12-19 ceiling-50 retest (10 against 11 in the unpruned beta), so
Crossref keeps one query per language in its matrix and the execution stop
rule governs the second one. The language matrix below is
the declared rule. A language outside the matrix for a source is not sent to
that source as a compiled query; the plan can still add it as a manual query.

Matrix justification, by how each source indexes text:
- openalex: title and abstract index is multilingual, with pt, en and es
  coverage; the three languages stay.
- scielo: the collection itself is trilingual (pt, en, es); the three stay.
- doaj: fielded search over a journal set with strong Latin American and
  Iberian open access coverage; pt, en and es stay.
- crossref: relevance text search over deposited metadata, often without
  abstracts. Spanish terms largely duplicate Portuguese cognates and mostly
  repeated records already found. Portuguese stays because the measured
  gain in the 2026-12-19 ceiling-50 test came from Portuguese compilation
  in DOAJ and Crossref. Spanish is pruned.
- semantic_scholar: corpus is predominantly English, with Brazilian venues
  present enough for Portuguese to stay. Spanish coverage is thin and its
  terms duplicate Portuguese cognates. Spanish is pruned.
"""
from __future__ import annotations

SOURCES = ("openalex", "scielo", "doaj", "crossref", "semantic_scholar")

LANGUAGE_MATRIX = {
    "openalex": ("pt", "en", "es"),
    "scielo": ("pt", "en", "es"),
    "doaj": ("pt", "en", "es"),
    "crossref": ("pt", "en"),
    "semantic_scholar": ("pt", "en"),
}

PRUNING_CRITERION = (
    "Compiled queries are pruned in three declared ways. First, one query per "
    "source joins every concept block and every language in the source "
    "language matrix in a single expression where the source accepts an "
    "expression. Crossref, which accepts only relevance text, keeps one "
    "query per language in its matrix. Second, a language outside the "
    "matrix for a source is not sent to that source. Third, during execution "
    "a query family (compiled queries of one source, or the SciELO "
    "indirect fallback) stops when a query brings "
    "zero new unique records after the family has already accumulated "
    "records, after two consecutive queries with zero new unique records, "
    "or when the source answers rate_limited or blocked. The SciELO ISSN "
    "layer stops only on rate_limited or blocked, because named journals "
    "are disjoint and an empty journal says nothing about the next one. "
    "Skipped queries "
    "are listed in the manifest under pruned_queries with the reason. "
    "Set config query_pruning to false to disable the execution stop."
)

def _quote(term):
    term = str(term).strip().replace('"', "")
    return f'"{term}"' if " " in term else term

def _terms(concept, language):
    terms = concept.get("terms") or {}
    values = terms.get(language) or []
    if isinstance(values, str):
        values = [values]
    return [str(v).strip() for v in values if str(v).strip()]

def _concept_terms(concept, languages):
    """Terms for one concept across languages, identical terms kept once."""
    seen, out = set(), []
    for language in languages:
        for term in _terms(concept, language):
            key = term.casefold()
            if key not in seen:
                seen.add(key)
                out.append(term)
    return out

def compile_concepts(concepts, sources=SOURCES, languages=("pt", "en", "es")):
    """Return one query dict per source.

    Blocks are joined with the operator the source accepts and languages in
    the source matrix are joined inside each block, so a plan in pt and en
    costs one query per source instead of two. Languages requested but
    outside the matrix are declared in languages_pruned, never sent.
    """
    if not isinstance(concepts, list) or not concepts:
        raise ValueError("concepts must be a nonempty list")
    for c in concepts:
        if not isinstance(c, dict) or not c.get("name") or not isinstance(c.get("terms"), dict):
            raise ValueError("each concept needs name and terms by language")
    requested = tuple(dict.fromkeys(languages))
    out = []
    for source in sources:
        if source not in SOURCES:
            raise ValueError("unsupported source in compiler: " + source)
        in_matrix = [lang for lang in requested if lang in LANGUAGE_MATRIX[source]]
        pruned = [lang for lang in requested if lang not in LANGUAGE_MATRIX[source]]
        if not in_matrix:
            continue
        # Crossref has no expression syntax to join languages with. One
        # relevance query per language preserves the ranking of each
        # language, and the execution stop rule prunes a repeated second.
        language_groups = [[lang] for lang in in_matrix] if source == "crossref" else [in_matrix]
        for included in language_groups:
            blocks, losses, used = [], [], []
            for concept in concepts:
                terms = _concept_terms(concept, included)
                if not terms:
                    losses.append(f"concept {concept['name']} has no terms in {'/'.join(included)} and was omitted")
                    continue
                used.append(concept["name"])
                if source == "doaj":
                    alts = []
                    for t in terms:
                        q = _quote(t)
                        alts.append(f"(title:{q} OR abstract:{q} OR keywords:{q})")
                    blocks.append("(" + " OR ".join(alts) + ")")
                elif source == "crossref":
                    blocks.append(" ".join(terms))
                elif source == "semantic_scholar":
                    blocks.append("(" + " | ".join(_quote(t) for t in terms) + ")")
                else:
                    blocks.append("(" + " OR ".join(_quote(t) for t in terms) + ")")
            if not blocks:
                continue
            if source == "crossref":
                query = " ".join(blocks)
                losses.append("Crossref query is relevance text search: boolean grouping, field restriction and exact-phrase force are lost")
            elif source == "semantic_scholar":
                query = " + ".join(blocks)
                losses.append("Semantic Scholar bulk syntax has no title/abstract field restriction in this adapter")
            elif source == "doaj":
                query = " AND ".join(blocks)
            elif source == "openalex":
                query = " AND ".join(blocks)
                losses.append("OpenAlex title/abstract scope is applied by the adapter parameter, not by field codes in the expression")
            else:
                query = " AND ".join(blocks)
                losses.append("SciELO portal expression is not field-restricted; portal availability is a separate layer")
            if len(included) > 1:
                losses.append("Languages " + "/".join(included) + " share one expression and one relevance ranking in this source")
            out.append({"source": source, "query": query, "language": "+".join(included),
                        "languages_included": included, "languages_pruned": pruned,
                        "compiled_from": {"concepts": used, "languages": included},
                        "translation_losses": losses})
    return out
