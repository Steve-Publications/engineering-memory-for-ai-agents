-- Chapter 04 | Forgetting Policies and Expiration | sql | source.md line 738
INSERT INTO memories (id, type, content, user_id, source_type,
                      created_at, expires_at)
VALUES ('mem-incident-4521', 'episodic', 'Incident 4521: payments API returned timeouts',
        'user-123', 'tool_output',
        '2026-08-01T00:00:00Z', '2026-09-01T00:00:00Z');  -- Expire after one month
