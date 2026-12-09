# Engineering Memory for AI Agents — Code Examples

This repository contains all the code snippets extracted from *Engineering Memory
for AI Agents* — a book that treats agent memory as an engineering discipline
rather than a feature. The snippets cover the full stack of building memory for
AI agents: memory taxonomies, schemas and data structures, storage backends
(SQLite, PostgreSQL, graph databases), retrieval pipelines (BM25, vector
search, hybrid ranking, rerankers), context engineering, memory architectures
for different agent types, correctness, security, evaluation, observability,
performance, and a staged roadmap from a minimal memory-enabled agent to a
scalable production architecture.

Everything here was pulled mechanically from `source.md`: all 88 fenced code
blocks, one file per block, each traceable back to its exact location in the
source. Use them as ready-to-adapt reference implementations while reading the
book, or as starting points for your own agent memory systems.

## How the snippets are organized

**Naming:** `<seq>-<section-slug>.<ext>` — the sequence number is per-chapter,
the slug comes from the section heading the snippet sits under (or its first lines,
if it appears before the first heading). Each file starts with a header comment
giving chapter, section, language, and the line in `source.md` it came from.

**Extensions:** `.py` python · `.sql` sql · `.cyp` cypher · `.json` json · `.mmd` mermaid · `.txt` unlabeled

`index.json` holds the full machine-readable index.


## Chapter 2: A Taxonomy of Agent Memory — 1 snippet

- [ch02/01-snippet-flowchart-tb-am-agent-mem.mmd](ch02/01-snippet-flowchart-tb-am-agent-mem.mmd) — (before first section) · mermaid · 25 lines · source.md:110

## Chapter 3: The Memory Lifecycle from Capture to Retrieval — 3 snippets

- [ch03/01-extracting-facts-entities-and-relations.txt](ch03/01-extracting-facts-entities-and-relations.txt) — Extracting Facts, Entities and Relations · txt · 6 lines · source.md:354
- [ch03/02-extracting-facts-entities-and-relations.json](ch03/02-extracting-facts-entities-and-relations.json) — Extracting Facts, Entities and Relations · json · 8 lines · source.md:383
- [ch03/03-from-capture-to-storage-the-memory-pipelin.mmd](ch03/03-from-capture-to-storage-the-memory-pipelin.mmd) — From Capture to Storage: The Memory Pipeline · mermaid · 15 lines · source.md:437

## Chapter 4: Representing Memories: Schemas and Data Structures — 9 snippets

- [ch04/01-designing-a-memory-schema.sql](ch04/01-designing-a-memory-schema.sql) — Designing a Memory Schema · sql · 18 lines · source.md:491
- [ch04/02-designing-a-memory-schema.sql](ch04/02-designing-a-memory-schema.sql) — Designing a Memory Schema · sql · 14 lines · source.md:524
- [ch04/03-importance-confidence-and-decay-scores.txt](ch04/03-importance-confidence-and-decay-scores.txt) — Importance, Confidence and Decay Scores · txt · 1 lines · source.md:616
- [ch04/04-importance-confidence-and-decay-scores.txt](ch04/04-importance-confidence-and-decay-scores.txt) — Importance, Confidence and Decay Scores · txt · 1 lines · source.md:631
- [ch04/05-deduplication-and-consolidation-strategies.py](ch04/05-deduplication-and-consolidation-strategies.py) — Deduplication and Consolidation Strategies · python · 5 lines · source.md:652
- [ch04/06-temporal-versioning-and-history-tracking.sql](ch04/06-temporal-versioning-and-history-tracking.sql) — Temporal Versioning and History Tracking · sql · 9 lines · source.md:692
- [ch04/07-temporal-versioning-and-history-tracking.json](ch04/07-temporal-versioning-and-history-tracking.json) — Temporal Versioning and History Tracking · json · 6 lines · source.md:712
- [ch04/08-forgetting-policies-and-expiration.sql](ch04/08-forgetting-policies-and-expiration.sql) — Forgetting Policies and Expiration · sql · 5 lines · source.md:738
- [ch04/09-forgetting-policies-and-expiration.py](ch04/09-forgetting-policies-and-expiration.py) — Forgetting Policies and Expiration · python · 12 lines · source.md:758

## Chapter 5: Storage Foundations from Files to Databases — 7 snippets

- [ch05/01-in-memory-structures-and-file-based-storag.py](ch05/01-in-memory-structures-and-file-based-storag.py) — In-Memory Structures and File-Based Storage · python · 30 lines · source.md:787
- [ch05/02-in-memory-structures-and-file-based-storag.py](ch05/02-in-memory-structures-and-file-based-storag.py) — In-Memory Structures and File-Based Storage · python · 28 lines · source.md:824
- [ch05/03-sqlite-with-full-text-search-fts5.py](ch05/03-sqlite-with-full-text-search-fts5.py) — SQLite with Full-Text Search (FTS5) · python · 132 lines · source.md:877
- [ch05/04-postgresql-for-structured-memory-at-scale.sql](ch05/04-postgresql-for-structured-memory-at-scale.sql) — PostgreSQL for Structured Memory at Scale · sql · 48 lines · source.md:1043
- [ch05/05-postgresql-for-structured-memory-at-scale.py](ch05/05-postgresql-for-structured-memory-at-scale.py) — PostgreSQL for Structured Memory at Scale · python · 26 lines · source.md:1104
- [ch05/06-graph-databases-for-relational-memory.cyp](ch05/06-graph-databases-for-relational-memory.cyp) — Graph Databases for Relational Memory · cypher · 22 lines · source.md:1211
- [ch05/07-graph-databases-for-relational-memory.cyp](ch05/07-graph-databases-for-relational-memory.cyp) — Graph Databases for Relational Memory · cypher · 5 lines · source.md:1238

## Chapter 6: Retrieval Systems for Finding What Matters — 13 snippets

- [ch06/01-lexical-retrieval-with-bm25.txt](ch06/01-lexical-retrieval-with-bm25.txt) — Lexical Retrieval with BM25 · txt · 2 lines · source.md:1271
- [ch06/02-lexical-retrieval-with-bm25.py](ch06/02-lexical-retrieval-with-bm25.py) — Lexical Retrieval with BM25 · python · 18 lines · source.md:1288
- [ch06/03-vector-similarity-search-internals.txt](ch06/03-vector-similarity-search-internals.txt) — Vector Similarity Search Internals · txt · 1 lines · source.md:1317
- [ch06/04-hybrid-retrieval-combining-lexical-and-sem.mmd](ch06/04-hybrid-retrieval-combining-lexical-and-sem.mmd) — Hybrid Retrieval: Combining Lexical and Semantic · mermaid · 14 lines · source.md:1349
- [ch06/05-hybrid-retrieval-combining-lexical-and-sem.py](ch06/05-hybrid-retrieval-combining-lexical-and-sem.py) — Hybrid Retrieval: Combining Lexical and Semantic · python · 2 lines · source.md:1376
- [ch06/06-hybrid-retrieval-combining-lexical-and-sem.txt](ch06/06-hybrid-retrieval-combining-lexical-and-sem.txt) — Hybrid Retrieval: Combining Lexical and Semantic · txt · 1 lines · source.md:1387
- [ch06/07-hybrid-retrieval-combining-lexical-and-sem.py](ch06/07-hybrid-retrieval-combining-lexical-and-sem.py) — Hybrid Retrieval: Combining Lexical and Semantic · python · 22 lines · source.md:1395
- [ch06/08-hybrid-retrieval-combining-lexical-and-sem.py](ch06/08-hybrid-retrieval-combining-lexical-and-sem.py) — Hybrid Retrieval: Combining Lexical and Semantic · python · 12 lines · source.md:1424
- [ch06/09-metadata-filtering-and-constrained-search.sql](ch06/09-metadata-filtering-and-constrained-search.sql) — Metadata Filtering and Constrained Search · sql · 4 lines · source.md:1458
- [ch06/10-reciprocal-rank-fusion-and-multi-signal-ra.py](ch06/10-reciprocal-rank-fusion-and-multi-signal-ra.py) — Reciprocal Rank Fusion and Multi-Signal Ranking · python · 11 lines · source.md:1482
- [ch06/11-rerankers-and-cross-encoders.py](ch06/11-rerankers-and-cross-encoders.py) — Rerankers and Cross-Encoders · python · 18 lines · source.md:1526
- [ch06/12-temporal-and-graph-based-retrieval.sql](ch06/12-temporal-and-graph-based-retrieval.sql) — Temporal and Graph-Based Retrieval · sql · 12 lines · source.md:1564
- [ch06/13-temporal-and-graph-based-retrieval.cyp](ch06/13-temporal-and-graph-based-retrieval.cyp) — Temporal and Graph-Based Retrieval · cypher · 7 lines · source.md:1583

## Chapter 7: Context Engineering for Injecting Memories into Prompts — 9 snippets

- [ch07/01-token-budgets-and-context-constraints.py](ch07/01-token-budgets-and-context-constraints.py) — Token Budgets and Context Constraints · python · 20 lines · source.md:1636
- [ch07/02-relevance-vs-recency-in-memory-selection.py](ch07/02-relevance-vs-recency-in-memory-selection.py) — Relevance vs Recency in Memory Selection · python · 37 lines · source.md:1679
- [ch07/03-dynamic-context-assembly-strategies.txt](ch07/03-dynamic-context-assembly-strategies.txt) — Dynamic Context Assembly Strategies · txt · 4 lines · source.md:1747
- [ch07/04-hierarchical-and-recursive-summarization.py](ch07/04-hierarchical-and-recursive-summarization.py) — Hierarchical and Recursive Summarization · python · 13 lines · source.md:1771
- [ch07/05-hierarchical-and-recursive-summarization.mmd](ch07/05-hierarchical-and-recursive-summarization.mmd) — Hierarchical and Recursive Summarization · mermaid · 6 lines · source.md:1796
- [ch07/06-memory-scopes-namespaces-and-isolation.sql](ch07/06-memory-scopes-namespaces-and-isolation.sql) — Memory Scopes, Namespaces and Isolation · sql · 5 lines · source.md:1828
- [ch07/07-prompt-construction-with-retrieved-memorie.txt](ch07/07-prompt-construction-with-retrieved-memorie.txt) — Prompt Construction with Retrieved Memories · txt · 10 lines · source.md:1846
- [ch07/08-prompt-construction-with-retrieved-memorie.txt](ch07/08-prompt-construction-with-retrieved-memorie.txt) — Prompt Construction with Retrieved Memories · txt · 2 lines · source.md:1863
- [ch07/09-prompt-construction-with-retrieved-memorie.txt](ch07/09-prompt-construction-with-retrieved-memorie.txt) — Prompt Construction with Retrieved Memories · txt · 4 lines · source.md:1872

## Chapter 8: Memory Architectures for Agent Types — 5 snippets

- [ch08/01-memory-for-tool-using-agents.json](ch08/01-memory-for-tool-using-agents.json) — Memory for Tool-Using Agents · json · 12 lines · source.md:1906
- [ch08/02-coding-agents-and-repository-aware-memory.json](ch08/02-coding-agents-and-repository-aware-memory.json) — Coding Agents and Repository-Aware Memory · json · 8 lines · source.md:1961
- [ch08/03-research-agents-and-long-horizon-reasoning.json](ch08/03-research-agents-and-long-horizon-reasoning.json) — Research Agents and Long-Horizon Reasoning · json · 13 lines · source.md:2004
- [ch08/04-personal-assistants-and-user-centric-memor.py](ch08/04-personal-assistants-and-user-centric-memor.py) — Personal Assistants and User-Centric Memory · python · 11 lines · source.md:2102
- [ch08/05-autonomous-workflows-plans-and-checkpoints.json](ch08/05-autonomous-workflows-plans-and-checkpoints.json) — Autonomous Workflows, Plans and Checkpoints · json · 15 lines · source.md:2170

## Chapter 9: Frameworks, Integrations and Interoperability — 9 snippets

- [ch09/01-vendor-independent-memory-architecture.mmd](ch09/01-vendor-independent-memory-architecture.mmd) — Vendor-Independent Memory Architecture · mermaid · 11 lines · source.md:2234
- [ch09/02-integrating-with-model-apis-and-tool-calli.json](ch09/02-integrating-with-model-apis-and-tool-calli.json) — Integrating with Model APIs and Tool Calling · json · 24 lines · source.md:2271
- [ch09/03-integrating-with-model-apis-and-tool-calli.json](ch09/03-integrating-with-model-apis-and-tool-calli.json) — Integrating with Model APIs and Tool Calling · json · 8 lines · source.md:2300
- [ch09/04-integrating-with-model-apis-and-tool-calli.txt](ch09/04-integrating-with-model-apis-and-tool-calli.txt) — Integrating with Model APIs and Tool Calling · txt · 4 lines · source.md:2327
- [ch09/05-the-model-context-protocol-mcp-for-memory.py](ch09/05-the-model-context-protocol-mcp-for-memory.py) — The Model Context Protocol (MCP) for Memory Tools · python · 24 lines · source.md:2348
- [ch09/06-designing-a-memory-service-api.txt](ch09/06-designing-a-memory-service-api.txt) — Designing a Memory Service API · txt · 6 lines · source.md:2422
- [ch09/07-designing-a-memory-service-api.txt](ch09/07-designing-a-memory-service-api.txt) — Designing a Memory Service API · txt · 1 lines · source.md:2433
- [ch09/08-designing-a-memory-service-api.json](ch09/08-designing-a-memory-service-api.json) — Designing a Memory Service API · json · 15 lines · source.md:2449
- [ch09/09-designing-a-memory-service-api.txt](ch09/09-designing-a-memory-service-api.txt) — Designing a Memory Service API · txt · 3 lines · source.md:2471

## Chapter 10: Correctness, Reliability and Consistency — 5 snippets

- [ch10/01-contradictions-and-conflicting-information.py](ch10/01-contradictions-and-conflicting-information.py) — Contradictions and Conflicting Information · python · 18 lines · source.md:2530
- [ch10/02-contradictions-and-conflicting-information.txt](ch10/02-contradictions-and-conflicting-information.txt) — Contradictions and Conflicting Information · txt · 4 lines · source.md:2560
- [ch10/03-concurrency-race-conditions-and-consistenc.sql](ch10/03-concurrency-race-conditions-and-consistenc.sql) — Concurrency, Race Conditions and Consistency · sql · 3 lines · source.md:2635
- [ch10/04-concurrency-race-conditions-and-consistenc.py](ch10/04-concurrency-race-conditions-and-consistenc.py) — Concurrency, Race Conditions and Consistency · python · 6 lines · source.md:2647
- [ch10/05-backups-migrations-and-disaster-recovery.sql](ch10/05-backups-migrations-and-disaster-recovery.sql) — Backups, Migrations and Disaster Recovery · sql · 7 lines · source.md:2686

## Chapter 11: Security, Privacy and Access Control — 5 snippets

- [ch11/01-access-control-and-tenant-isolation.sql](ch11/01-access-control-and-tenant-isolation.sql) — Access Control and Tenant Isolation · sql · 10 lines · source.md:2738
- [ch11/02-access-control-and-tenant-isolation.py](ch11/02-access-control-and-tenant-isolation.py) — Access Control and Tenant Isolation · python · 19 lines · source.md:2764
- [ch11/03-handling-secrets-and-sensitive-data.py](ch11/03-handling-secrets-and-sensitive-data.py) — Handling Secrets and Sensitive Data · python · 24 lines · source.md:2826
- [ch11/04-prompt-injection-through-stored-memories.txt](ch11/04-prompt-injection-through-stored-memories.txt) — Prompt Injection Through Stored Memories · txt · 6 lines · source.md:2885
- [ch11/05-deletion-retention-and-auditability.sql](ch11/05-deletion-retention-and-auditability.sql) — Deletion, Retention and Auditability · sql · 9 lines · source.md:2932

## Chapter 12: Evaluating Agent Memory — 4 snippets

- [ch12/01-retrieval-metrics-precision-recall-and-ran.txt](ch12/01-retrieval-metrics-precision-recall-and-ran.txt) — Retrieval Metrics: Precision, Recall and Ranking · txt · 1 lines · source.md:2973
- [ch12/02-retrieval-metrics-precision-recall-and-ran.txt](ch12/02-retrieval-metrics-precision-recall-and-ran.txt) — Retrieval Metrics: Precision, Recall and Ranking · txt · 1 lines · source.md:2981
- [ch12/03-retrieval-metrics-precision-recall-and-ran.txt](ch12/03-retrieval-metrics-precision-recall-and-ran.txt) — Retrieval Metrics: Precision, Recall and Ranking · txt · 1 lines · source.md:2995
- [ch12/04-retrieval-metrics-precision-recall-and-ran.txt](ch12/04-retrieval-metrics-precision-recall-and-ran.txt) — Retrieval Metrics: Precision, Recall and Ranking · txt · 2 lines · source.md:3003

## Chapter 13: Observability, Debugging and Diagnostics — 4 snippets

- [ch13/01-memory-traces-and-retrieval-logs.json](ch13/01-memory-traces-and-retrieval-logs.json) — Memory Traces and Retrieval Logs · json · 19 lines · source.md:3183
- [ch13/02-ranking-explanations-and-decision-auditing.json](ch13/02-ranking-explanations-and-decision-auditing.json) — Ranking Explanations and Decision Auditing · json · 11 lines · source.md:3232
- [ch13/03-token-accounting-and-context-visibility.py](ch13/03-token-accounting-and-context-visibility.py) — Token Accounting and Context Visibility · python · 18 lines · source.md:3271
- [ch13/04-token-accounting-and-context-visibility.txt](ch13/04-token-accounting-and-context-visibility.txt) — Token Accounting and Context Visibility · txt · 1 lines · source.md:3300

## Chapter 14: Performance, Cost and Scale Engineering — 2 snippets

- [ch14/01-storage-growth-modeling-and-cost-projectio.txt](ch14/01-storage-growth-modeling-and-cost-projectio.txt) — Storage Growth Modeling and Cost Projections · txt · 15 lines · source.md:3484
- [ch14/02-caching-batching-and-throughput.py](ch14/02-caching-batching-and-throughput.py) — Caching, Batching and Throughput · python · 6 lines · source.md:3548

## Chapter 15: Building a Production Memory System via a Staged Roadmap — 12 snippets

- [ch15/01-stage-1-minimal-memory-with-conversation-h.py](ch15/01-stage-1-minimal-memory-with-conversation-h.py) — Stage 1: Minimal Memory with Conversation History · python · 56 lines · source.md:3656
- [ch15/02-stage-2-persistent-structured-memory-in-sq.py](ch15/02-stage-2-persistent-structured-memory-in-sq.py) — Stage 2: Persistent Structured Memory in SQLite · python · 149 lines · source.md:3734
- [ch15/03-stage-3-lexical-and-semantic-retrieval-wit.py](ch15/03-stage-3-lexical-and-semantic-retrieval-wit.py) — Stage 3: Lexical and Semantic Retrieval with Hybrid Ranking · python · 138 lines · source.md:3911
- [ch15/04-stage-4-consolidation-forgetting-and-tempo.py](ch15/04-stage-4-consolidation-forgetting-and-tempo.py) — Stage 4: Consolidation, Forgetting and Temporal Reasoning · python · 31 lines · source.md:4077
- [ch15/05-stage-4-consolidation-forgetting-and-tempo.py](ch15/05-stage-4-consolidation-forgetting-and-tempo.py) — Stage 4: Consolidation, Forgetting and Temporal Reasoning · python · 41 lines · source.md:4113
- [ch15/06-stage-4-consolidation-forgetting-and-tempo.py](ch15/06-stage-4-consolidation-forgetting-and-tempo.py) — Stage 4: Consolidation, Forgetting and Temporal Reasoning · python · 23 lines · source.md:4159
- [ch15/07-stage-4-consolidation-forgetting-and-tempo.sql](ch15/07-stage-4-consolidation-forgetting-and-tempo.sql) — Stage 4: Consolidation, Forgetting and Temporal Reasoning · sql · 32 lines · source.md:4187
- [ch15/08-stage-5-provenance-evaluation-observabilit.sql](ch15/08-stage-5-provenance-evaluation-observabilit.sql) — Stage 5: Provenance, Evaluation, Observability and Security · sql · 5 lines · source.md:4234
- [ch15/09-stage-5-provenance-evaluation-observabilit.py](ch15/09-stage-5-provenance-evaluation-observabilit.py) — Stage 5: Provenance, Evaluation, Observability and Security · python · 25 lines · source.md:4246
- [ch15/10-stage-5-provenance-evaluation-observabilit.py](ch15/10-stage-5-provenance-evaluation-observabilit.py) — Stage 5: Provenance, Evaluation, Observability and Security · python · 40 lines · source.md:4278
- [ch15/11-stage-6-scalable-multi-agent-production-ar.mmd](ch15/11-stage-6-scalable-multi-agent-production-ar.mmd) — Stage 6: Scalable Multi-Agent Production Architecture · mermaid · 14 lines · source.md:4341
- [ch15/12-stage-6-scalable-multi-agent-production-ar.sql](ch15/12-stage-6-scalable-multi-agent-production-ar.sql) — Stage 6: Scalable Multi-Agent Production Architecture · sql · 34 lines · source.md:4368

**Total: 88 snippets** (31 python, 15 sql, 11 json, 22 unlabeled, 6 mermaid, 3 cypher).
