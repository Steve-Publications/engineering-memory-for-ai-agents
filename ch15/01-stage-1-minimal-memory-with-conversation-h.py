# Chapter 15 | Stage 1: Minimal Memory with Conversation History | python | source.md line 3656
import uuid
from datetime import datetime, timezone
from typing import List, Dict

class MinimalAgentMemory:
    def __init__(self, max_turns=20):
        self.conversations: Dict[str, List[Dict]] = {}  # session_id -> turns
        self.max_turns = max_turns
    
    def add_turn(self, session_id: str, role: str, content: str):
        if session_id not in self.conversations:
            self.conversations[session_id] = []
        
        turn = {
            "id": str(uuid.uuid4()),
            "role": role,  # "user" or "assistant"
            "content": content,
            "timestamp": datetime.now(timezone.utc).isoformat()
        }
        self.conversations[session_id].append(turn)
        
        # Trim old turns if exceeding limit
        if len(self.conversations[session_id]) > self.max_turns:
            self.conversations[session_id] = self.conversations[session_id][-self.max_turns:]
    
    def get_context(self, session_id: str) -> List[Dict]:
        """Get recent conversation turns for context."""
        return self.conversations.get(session_id, [])

# Agent using minimal memory
class MinimalAgent:
    def __init__(self):
        self.memory = MinimalAgentMemory(max_turns=20)
    
    def respond(self, session_id: str, user_message: str) -> str:
        # Get conversation context
        history = self.memory.get_context(session_id)
        
        # Build prompt with history
        prompt = self.build_prompt(history, user_message)
        
        # Get response from LLM
        response = call_llm(prompt)
        
        # Store both turns
        self.memory.add_turn(session_id, "user", user_message)
        self.memory.add_turn(session_id, "assistant", response)
        
        return response
    
    def build_prompt(self, history, current_message):
        messages = [{"role": "system", "content": "You are a helpful assistant."}]
        for turn in history:
            messages.append({"role": turn["role"], "content": turn["content"]})
        messages.append({"role": "user", "content": current_message})
        return messages
