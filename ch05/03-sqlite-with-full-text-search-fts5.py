# Chapter 05 | SQLite with Full-Text Search (FTS5) | python | source.md line 877
import sqlite3
import uuid
from datetime import datetime, timezone

class SQLiteMemoryStore:
    def __init__(self, db_path="agent_memory.db"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()
    
    def _create_tables(self):
        cursor = self.conn.cursor()
        
        # Main memories table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id TEXT PRIMARY KEY,
                type TEXT NOT NULL,
                content TEXT NOT NULL,
                user_id TEXT,
                agent_id TEXT,
                source_type TEXT,
                entities TEXT,  -- JSON array stored as text
                topics TEXT,   -- JSON array stored as text
                confidence REAL DEFAULT 0.5,
                importance REAL DEFAULT 0.5,
                created_at TEXT NOT NULL,
                updated_at TEXT,
                expires_at TEXT,
                is_active INTEGER DEFAULT 1
            )
        """)
        
        # FTS5 virtual table for full-text search
        cursor.execute("""
            CREATE VIRTUAL TABLE IF NOT EXISTS memories_fts USING fts5(
                content,
                type,
                topics,
                content='memories',
                content_rowid='rowid'
            )
        """)
        
        # Triggers to keep FTS index in sync
        cursor.execute("""
            CREATE TRIGGER IF NOT EXISTS memories_ai AFTER INSERT ON memories BEGIN
                INSERT INTO memories_fts(rowid, content, type, topics)
                VALUES (new.rowid, new.content, new.type, new.topics);
            END
        """)
        
        cursor.execute("""
            CREATE TRIGGER IF NOT EXISTS memories_ad AFTER DELETE ON memories BEGIN
                INSERT INTO memories_fts(memories_fts, rowid, content, type, topics)
                VALUES('delete', old.rowid, old.content, old.type, old.topics);
            END
        """)
        
        cursor.execute("""
            CREATE TRIGGER IF NOT EXISTS memories_au AFTER UPDATE ON memories BEGIN
                INSERT INTO memories_fts(memories_fts, rowid, content, type, topics)
                VALUES('delete', old.rowid, old.content, old.type, old.topics);
                INSERT INTO memories_fts(rowid, content, type, topics)
                VALUES (new.rowid, new.content, new.type, new.topics);
            END
        """)
        
        # Indexes for common query patterns
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_memories_user ON memories(user_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_memories_type ON memories(type)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_memories_active ON memories(is_active)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_memories_created ON memories(created_at)")
        
        self.conn.commit()
    
    def add(self, content, user_id=None, type="semantic", **kwargs):
        memory_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()
        
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO memories (id, type, content, user_id, created_at, updated_at,
                                confidence, importance, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1)
        """, (memory_id, type, content, user_id, now, now,
              kwargs.get("confidence", 0.7), kwargs.get("importance", 0.5)))
        
        self.conn.commit()
        return memory_id
    
    def search_bm25(self, query, user_id=None, limit=10):
        """Search using FTS5 with BM25 ranking."""
        cursor = self.conn.cursor()
        
        # Build query with optional user filter via JOIN.
        # MATCH must reference the FTS table name directly - an alias
        # on the left side of MATCH raises "no such column".
        if user_id:
            sql = """
                SELECT m.*, memories_fts.rank as relevance
                FROM memories m
                INNER JOIN memories_fts ON m.rowid = memories_fts.rowid
                WHERE memories_fts MATCH ?
                AND m.user_id = ?
                AND m.is_active = 1
                ORDER BY bm25(memories_fts)
                LIMIT ?
            """
            cursor.execute(sql, (query, user_id, limit))
        else:
            sql = """
                SELECT m.*, memories_fts.rank as relevance
                FROM memories m
                INNER JOIN memories_fts ON m.rowid = memories_fts.rowid
                WHERE memories_fts MATCH ?
                AND m.is_active = 1
                ORDER BY bm25(memories_fts)
                LIMIT ?
            """
            cursor.execute(sql, (query, limit))
        
        return [dict(row) for row in cursor.fetchall()]
    
    def get_by_id(self, memory_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM memories WHERE id = ?", (memory_id,))
        row = cursor.fetchone()
        return dict(row) if row else None
    
    def close(self):
        self.conn.close()
