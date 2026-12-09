// Chapter 06 | Temporal and Graph-Based Retrieval | cypher | source.md line 1583
// Find all memories about technologies used by projects Jane owns
MATCH (u:User {name: "Jane Smith"})-[:OWNS]->(p:Project)-[:USES_TECHNOLOGY]->(t:Technology)
<-[:MENTIONS]-(m:Memory)
// created_at must be projected to be used in ORDER BY of a DISTINCT return
RETURN DISTINCT m.content, t.name, m.created_at
ORDER BY m.created_at DESC
LIMIT 15
