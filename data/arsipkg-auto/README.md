# ArsipKG-Auto: Populated Knowledge Graph

The automatically populated knowledge graph produced by the four-stage pipeline described in the paper.

## 📊 Statistics

| Metric | Value |
|---|---|
| Total individuals (nodes) | **1,211** |
| Total edges | **1,903** |
| Connected components | **1** (fully connected) |
| Graph expansion vs corpus | **1.09×** |
| Graph density | 0.00131 |

## 🧮 Decomposition

**Individuals (1,211 total)**:
- Peraturan (Regulations): 670  (614 in-corpus materialized as 609 + 61 external discovered)
- Tanggal (Dates): 360
- Lembaga (Institutions): 133
- Pejabat (Officials): 42
- Kategori (Categories): 6

**Edges (1,903 total)**:
- menerbitkan: 609
- mengatur: 609
- berlakuPada: 535
- ditetapkanOleh: 62
- dicabutOleh: 47
- menggantikan: 6
- menggantikan_sebagian: 35

Provenance: Stage 3A (metadata-anchored) = 1,862 edges; Stage 3B (LLM-extracted supersession) = 41 edges.

## 📁 Files

| File | Format | Use Case |
|---|---|---|
| `arsipkg-auto.ttl` | Turtle (W3C RDF) | Apache Jena, GraphDB, Stardog, rdflib |
| `arsipkg-auto.nt` | N-Triples | Streaming load, line-by-line parsing |
| `arsipkg-auto.jsonld` | JSON-LD | Web / JSON RDF tooling |
| `arsipkg-auto.cypher` | Neo4j Cypher | Neo4j Desktop, Neo4j Browser |
| `arsipkg-auto.graphml` | GraphML | Gephi, networkx, Cytoscape |
| `all_triples_complete.csv` | CSV edge list | pandas, quick inspection |
| `graph_statistics.json` | JSON | Summary counts |
| `neo4j-admin-import/` | CSV (per-type nodes + relationships) | `neo4j-admin database import` |

## 📜 License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
