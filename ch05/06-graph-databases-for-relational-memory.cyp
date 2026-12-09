// Chapter 05 | Graph Databases for Relational Memory | cypher | source.md line 1211
// Create entities
CREATE (u:User {id: "user-123", name: "Jane Smith"})
CREATE (p:Project {id: "proj-alpha", name: "Alpha", tech_stack: ["Python", "PostgreSQL"]})
CREATE (s:Service {id: "svc-beta", name: "Beta Service"})

// Create relationships
CREATE (u)-[:OWNS]->(p)
CREATE (p)-[:USES_TECHNOLOGY]->(:Technology {name: "PostgreSQL"})
CREATE (s)-[:DEPENDS_ON]->(:Service {id: "svc-gamma"})

// Store a memory as a node with relationships to entities
CREATE (m:Memory {
    id: "mem-456",
    type: "semantic",
    content: "Project Alpha uses PostgreSQL 15 for data storage",
    confidence: 0.9,
    created_at: datetime()
})
CREATE (m)-[:ABOUT]->(p)
// MERGE reuses the existing Technology node instead of duplicating it
MERGE (t:Technology {name: "PostgreSQL"})
CREATE (m)-[:MENTIONS]->(t)
