import uuid
from chat_session import ChatSession

def export_transcript(session: ChatSession) -> str:
    lines = [f"# Transcript ({session.session_id})"]
    for msg in session.history:
        lines.append(f"**{msg.role.title()}:** {msg.content}")
    return "\n\n".join(lines)
