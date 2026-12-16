from __future__ import annotations
from dataclasses import dataclass, field
from chat_session import ChatSession, stream_mock_reply

MAX_INPUT_CHARS = 2000
MAX_USER_TURNS = 20

@dataclass
class GuardedChatController:
    session: ChatSession = field(default_factory=lambda: ChatSession(max_turns=6))
    user_turn_count: int = 0

    def handle_message(self, raw_text: str) -> str:
        text = raw_text.strip()
        if not text:
            return "Please enter a question before sending."
        if len(text) > MAX_INPUT_CHARS:
            return f"Message too long ({len(text)} chars). Please keep questions under {MAX_INPUT_CHARS} characters."
        if self.user_turn_count >= MAX_USER_TURNS:
            return "Session turn limit reached. Click Clear Conversation to start a new session."
        self.user_turn_count += 1
        return "".join(stream_mock_reply(self.session, text)).strip()

if __name__ == "__main__":
    ctrl = GuardedChatController()
    print("Empty :", ctrl.handle_message("   "))
    print("Long  :", ctrl.handle_message("x" * 2500))
    print("Valid :", ctrl.handle_message("How do I fix SSO?"))
    print("Turns :", ctrl.user_turn_count)
