from __future__ import annotations
from dataclasses import dataclass, field
from typing import Iterator
import uuid

@dataclass(frozen=True)
class ChatMessage:
    role: str  # "system" | "user" | "assistant"
    content: str

@dataclass
class ChatSession:
    session_id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])
    system_prompt: str = "You are SupportPulse Chat, a concise technical support assistant."
    max_turns: int = 6
    history: list[ChatMessage] = field(default_factory=list)

    def add_user_message(self, text: str) -> None:
        cleaned = text.strip()
        if not cleaned:
            raise ValueError("User message cannot be empty")
        self.history.append(ChatMessage(role="user", content=cleaned))
        self._trim()

    def add_assistant_message(self, text: str) -> None:
        self.history.append(ChatMessage(role="assistant", content=text.strip()))
        self._trim()

    def _trim(self) -> None:
        max_msgs = self.max_turns * 2
        if len(self.history) > max_msgs:
            self.history = self.history[-max_msgs:]

    def build_payload(self) -> list[dict[str, str]]:
        msgs = [{"role": "system", "content": self.system_prompt}]
        msgs.extend({"role": m.role, "content": m.content} for m in self.history)
        return msgs

def stream_mock_reply(session: ChatSession, user_text: str) -> Iterator[str]:
    session.add_user_message(user_text)
    if "sso" in user_text.lower():
        full = "Check your IdP certificate under Settings > Security > SAML Configuration."
    elif "invoice" in user_text.lower() or "refund" in user_text.lower():
        full = "Please share your ORD- invoice ID so we can verify the duplicate charge."
    else:
        full = f"Received ({len(session.build_payload())} msgs in context). How else can I help?"
    chunks: list[str] = []
    for word in full.split():
        token = word + " "
        chunks.append(token)
        yield token
    session.add_assistant_message("".join(chunks))

if __name__ == "__main__":
    sess = ChatSession(max_turns=2)
    for turn in ["Hi, I have an invoice issue.", "It is ORD-1024.", "Also SSO fails."]:
        streamed = "".join(stream_mock_reply(sess, turn))
        print(f"User: {turn}")
        print(f"Bot : {streamed.strip()}")
    print(f"Session {sess.session_id} retained {len(sess.history)} history msgs (max_turns=2 -> 4).")
