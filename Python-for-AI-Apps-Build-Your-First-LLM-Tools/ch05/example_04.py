from __future__ import annotations
import json
import sqlite3
from chat_session import ChatMessage, ChatSession

class SQLiteSessionStore:
    def __init__(self, db_path: str = ":memory:") -> None:
        self.conn = sqlite3.connect(db_path)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS sessions (session_id TEXT PRIMARY KEY, payload TEXT NOT NULL)"
        )
        self.conn.commit()

    def save(self, session: ChatSession) -> None:
        payload = json.dumps({
            "session_id": session.session_id,
            "system_prompt": session.system_prompt,
            "max_turns": session.max_turns,
            "history": [{"role": m.role, "content": m.content} for m in session.history],
        })
        self.conn.execute(
            "INSERT OR REPLACE INTO sessions (session_id, payload) VALUES (?, ?)",
            (session.session_id, payload),
        )
        self.conn.commit()

    def load(self, session_id: str) -> ChatSession | None:
        row = self.conn.execute(
            "SELECT payload FROM sessions WHERE session_id = ?",
            (session_id,),
        ).fetchone()
        if not row:
            return None
        data = json.loads(row[0])
        return ChatSession(
            session_id=data["session_id"],
            system_prompt=data["system_prompt"],
            max_turns=data["max_turns"],
            history=[ChatMessage(**m) for m in data["history"]],
        )

if __name__ == "__main__":
    store = SQLiteSessionStore(":memory:")
    orig = ChatSession(session_id="sess-42", max_turns=4)
    orig.add_user_message("My webhook signature fails.")
    orig.add_assistant_message("Verify X-Pulse-Signature with HMAC-SHA256.")
    store.save(orig)

    restored = store.load("sess-42")
    assert restored is not None
    print("Restored session:", restored.session_id, "messages:", len(restored.history))
    print("Last reply:", restored.history[-1].content)
