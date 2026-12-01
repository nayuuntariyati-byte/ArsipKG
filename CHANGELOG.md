# Changelog

## [1.1.0] — 2026-12-01 (Round 2 revision)

Aligned the repository with the Round 2 revision of the manuscript. Several Round 1
artifacts that are no longer part of the paper were corrected or removed; no
experimental claim was strengthened.

### Fixed — knowledge graph
- Regenerated all KG serializations from the final graph: **1,211 nodes / 1,903 edges**
  (was 1,144 / 1,908). Updated `arsipkg-auto.{cypher,ttl,nt,jsonld,graphml}`,
  `graph_statistics.json`, and `neo4j-admin-import/*.csv`; added `all_triples_complete.csv`.
  Node decomposition 670/360/133/42/6; edge decomposition
  609/609/535/62/47/6/35 (Stage 3A = 1,862, Stage 3B = 41).
- Ontology `dicabutOleh` range corrected from `Pejabat` to `Peraturan`
  (`.ttl/.owl/.rdf`), matching the KG data (Peraturan → Peraturan); comment updated.
- Ontology annotation "1,911 axioms" → "1,903".

### Fixed — tables and docs
- `tables/Table_1…9` + `LLMFewShotKGQA_Tables.xlsx` regenerated to the Round 2 values:
  removed "109%" (→ 1.09×), "1,911" edges, the withdrawn "QA Retention 103.1%" and the
  Semi-manual comparison columns; corrected per-relation counts (Table 6), Stage 3A
  precision (Table 5 = 0.987), fair-subset N=25 (Table 4); Table 9 is now the coverage
  ablation (0.669/0.636/0.628/0.628/0.637; Wilcoxon p = 0.561, Mann-Kendall p = 0.462).
- `Table_3` quantization note corrected: "BitsAndBytes; inference only" (was "/ QLoRA").
- `docs/REPRODUCIBILITY.md`, `data/arsipkg-auto/README.md`, `code/evaluation/README.md`,
  `code/pipeline/stage4_kg_population.py`, `code/requirements.txt`: removed 1,911 / 103.1% /
  p = 0.027 / QLoRA references.
- `CITATION.cff`: version 1.1.0, real Zenodo DOI (10.5281/zenodo.20569080), 1,903 edges.

### Added
- `data/arsipqa-v1/arsipqa_v1_final.jsonl` / `.csv` — 86-question benchmark regenerated
  deterministically (seed = 42) from the final KG for the Cypher-template evaluation.
- `code/cypher_templates/cypher_qa_regenerate_and_eval.py` — no-Neo4j regeneration + eval
  reproducing the 1.000 exact-match result across templates T1–T7.
- `results/coverage_ablation/` — Round 2 coverage ablation outputs and statistical tests.

### Removed
- `code/evaluation/qa_eval_artifacts/` — the withdrawn "Semi-manual KG" Table 6 evaluation
  (Opsi A/B), including its 103.1% / 1000% retention figures and the p = 0.027 claim. The
  coverage ablation (Section 5.5) and the Cypher-template evaluation (Appendix B) replace it.

## [1.0.0] — 2026-06-05 (Round 1 submission)
- Initial public release accompanying the original JDSA submission.
