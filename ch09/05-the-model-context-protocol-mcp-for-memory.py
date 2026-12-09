# Chapter 09 | The Model Context Protocol (MCP) for Memory Tools | python | source.md line 2348
# Minimal MCP memory server in Python (mcp >= 2.0)
from mcp.server.mcpserver import MCPServer

server = MCPServer("agent-memory")
memory_store = {}  # id -> memory record

@server.tool()
def store_memory(content: str, type: str = "fact") -> str:
    """Store a new memory"""
    memory_id = str(len(memory_store) + 1)
    memory_store[memory_id] = {"content": content, "type": type}
    return f"Stored memory {memory_id}"

@server.tool()
def search_memories(query: str, limit: int = 10) -> str:
    """Search stored agent memories"""
    matches = [m["content"] for m in memory_store.values()
               if query.lower() in m["content"].lower()][:limit]
    if not matches:
        return "No matching memories."
    return "\n".join(f"{i}. {r}" for i, r in enumerate(matches, 1))

if __name__ == "__main__":
    server.run()  # stdio transport: clients launch this script directly
