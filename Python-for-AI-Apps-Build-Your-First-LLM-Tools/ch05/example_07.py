from chat_session import ChatSession

def safe_stream_reply(session: ChatSession, user_text: str):
    session.add_user_message(user_text)
    full = "Check your IdP certificate under Settings > Security."
    collected: list[str] = []
    try:
        for word in full.split():
            tok = word + " "
            collected.append(tok)
            yield tok
    finally:
        if collected:
            session.add_assistant_message("".join(collected))

s = ChatSession()
gen = safe_stream_reply(s, "SSO broken")
for _ in range(3):
    next(gen)
gen.close()
print("Saved partial:", s.history[-1].content)
