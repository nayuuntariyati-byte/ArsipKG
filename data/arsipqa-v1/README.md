# ArsipQA — Question-Answering Benchmarks

This directory contains **two** related benchmarks. They serve different experiments in the paper and should not be conflated.

## 1. ArsipQA-v1 (90 questions) — coverage ablation
90 question-answer pairs across 7 question types, used for the **KG coverage ablation study** (Section 5.5, Table 9 / Fig. 7). Retrieval-augmented generation is evaluated at five KG coverage levels (0%, 25%, 50%, 75%, 100%). The headline finding: adding KG context does **not** significantly improve BERTScore over the LLM-only baseline (Wilcoxon 100% vs 50%: p = 0.561; Mann-Kendall trend: p = 0.462).

- `arsipqa_v1.jsonl` / `arsipqa_v1.csv`

## 2. ArsipQA-v1-final (86 questions) — Cypher-template evaluation
86 questions **deterministically regenerated from the final ArsipKG-Auto** (seed = 42), one question type per Cypher template (T1–T7, Appendix B). Used for the **structured-query evaluation**, which achieves **1.000 exact-match precision** on all 86 questions. Regenerating from the final KG guarantees every gold answer resolves against the released graph (the original 90-question set was generated from an earlier KG snapshot, so a few supersession questions no longer resolved).

- `arsipqa_v1_final.jsonl` / `arsipqa_v1_final.csv`
- Regeneration + evaluation (no Neo4j required): `code/cypher_templates/cypher_qa_regenerate_and_eval.py`

### ArsipQA-v1-final distribution (86 questions)

| Template | Question type | N |
|---|---|---|
| T1 | menerbitkan | 20 |
| T2 | berlakuPada | 15 |
| T3 | mengatur | 15 |
| T4 | ditetapkanOleh | 10 |
| T5 | menggantikan | 6 |
| T6 | menggantikan_sebagian | 10 |
| T7 | multi_hop | 10 |
| **Total** | | **86** |

## Quality validation
See `data/validation/` for the inter-annotator quality assessment of the ArsipQA pairs.
