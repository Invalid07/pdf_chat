from typing import List, Dict
from datetime import datetime
import json
import os

class SessionMemory:
    def __init__(self, session_id: str = "default"):
        self.session_id = session_id
        self.messages: List[Dict] = []
        self.uploaded_files: List[str] = []
        self.metadata = {
            "created_at": datetime.now().isoformat(),
            "last_updated": datetime.now().isoformat()
        }
        self.memory_file = f"session_{session_id}.json"

    def add_message(self, role: str, content: str, metadata: Dict = None):
        """Add a message to the session."""
        message = {
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat(),
            "metadata": metadata or {}
        }
        self.messages.append(message)
        self._update_timestamp()

    def add_file(self, filename: str):
        """Track an uploaded file."""
        if filename not in self.uploaded_files:
            self.uploaded_files.append(filename)
        self._update_timestamp()

    def get_chat_history(self) -> List[Dict]:
        """Get the chat history."""
        return self.messages

    def get_context_for_llm(self) -> str:
        """Format messages for LLM context."""
        context = ""
        for msg in self.messages[-10:]:  # Last 10 messages
            context += f"{msg['role'].upper()}: {msg['content']}\n\n"
        return context

    def clear_session(self):
        """Clear all session data."""
        self.messages = []
        self.uploaded_files = []
        self.metadata["last_updated"] = datetime.now().isoformat()

    def save_session(self):
        """Persist session to file."""
        session_data = {
            "session_id": self.session_id,
            "messages": self.messages,
            "uploaded_files": self.uploaded_files,
            "metadata": self.metadata
        }
        with open(self.memory_file, "w") as f:
            json.dump(session_data, f, indent=2)

    def load_session(self):
        """Load session from file."""
        if os.path.exists(self.memory_file):
            with open(self.memory_file, "r") as f:
                session_data = json.load(f)
                self.messages = session_data.get("messages", [])
                self.uploaded_files = session_data.get("uploaded_files", [])
                self.metadata = session_data.get("metadata", {})

    def _update_timestamp(self):
        """Update the last_updated timestamp."""
        self.metadata["last_updated"] = datetime.now().isoformat()
