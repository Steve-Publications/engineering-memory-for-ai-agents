-- Chapter 15 | Stage 6: Scalable Multi-Agent Production Architecture | sql | source.md line 4368
ALTER TABLE memories_vector ADD COLUMN scope VARCHAR(20) DEFAULT 'private';
ALTER TABLE memories_vector ADD COLUMN team_id UUID;
ALTER TABLE memories_vector ADD COLUMN project_id UUID;
ALTER TABLE memories_vector ADD COLUMN agent_id UUID;
-- Values for scope: 'global', 'team', 'project', 'private'

-- The requesting agent identifies itself via a per-connection setting
CREATE OR REPLACE FUNCTION current_agent_id() RETURNS UUID AS $$
    SELECT current_setting('app.current_agent_id', true)::uuid
$$ LANGUAGE sql STABLE;

CREATE TABLE access_policies (
    agent_id UUID NOT NULL,
    team_id UUID,
    project_id UUID,
    PRIMARY KEY (agent_id, team_id, project_id)
);

-- Access control view ensuring agents only see authorized memories.
-- LEFT JOIN: global memories need no policy row; team/project grants come
-- from a matching access_policies row; private memories belong to the agent.
CREATE VIEW authorized_memories AS
SELECT m.*
FROM memories_vector m
LEFT JOIN access_policies ap
    ON ap.agent_id = current_agent_id()
    AND (ap.team_id = m.team_id OR ap.project_id = m.project_id)
WHERE m.is_active = TRUE
  AND (
    (m.scope = 'global') OR
    (m.scope = 'team' AND ap.team_id = m.team_id) OR
    (m.scope = 'project' AND ap.project_id = m.project_id) OR
    (m.scope = 'private' AND m.agent_id = current_agent_id())
  );
