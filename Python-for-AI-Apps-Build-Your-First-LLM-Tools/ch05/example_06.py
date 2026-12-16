from __future__ import annotations
from chat_session import ChatSession
from rag_qa import DOCS, build_index, retrieve

def answer_turn_with_rag(session: ChatSession, user_question: str) -> str:
    session.add_user_message(user_question)
    kb = build_index(DOCS)
    hits = retrieve(kb, user_question, top_k=1, min_score=0.20)
    if hits:
        score, chunk = hits[0]
        reply = f"Per {chunk.source} (score={score}): {chunk.text}"
    else:
        reply = "I could not find a matching doc. Would you like me to escalate to human support?"
    session.add_assistant_message(reply)
    return reply

if __name__ == "__main__":
    chat = ChatSession(max_turns=4)
    print("Turn 1:", answer_turn_with_rag(chat, "How do I rotate my webhook secret?"))
    print("History length:", len(chat.history))
