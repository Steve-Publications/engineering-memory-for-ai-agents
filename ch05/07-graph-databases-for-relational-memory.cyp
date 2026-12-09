// Chapter 05 | Graph Databases for Relational Memory | cypher | source.md line 1238
// Find all memories about projects owned by Jane Smith
MATCH (u:User {name: "Jane Smith"})-[:OWNS]->(p:Project)<-[:ABOUT]-(m:Memory)
RETURN m.content, p.name
ORDER BY m.created_at DESC
LIMIT 10
