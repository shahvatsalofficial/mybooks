import streamlit as st
from chat_session import ChatSession, stream_mock_reply

st.set_page_config(page_title="SupportPulse Chat", page_icon=":speech_balloon:")
st.title("SupportPulse Assistant")

if "chat" not in st.session_state:
    st.session_state["chat"] = ChatSession(max_turns=6)

session: ChatSession = st.session_state["chat"]

with st.sidebar:
    st.caption(f"Session ID: {session.session_id}")
    if st.button("Clear Conversation"):
        st.session_state["chat"] = ChatSession(max_turns=6)
        st.rerun()

for msg in session.history:
    with st.chat_message(msg.role):
        st.markdown(msg.content)

if prompt := st.chat_input("Ask SupportPulse about billing, SSO, or webhooks..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        st.write_stream(stream_mock_reply(session, prompt))
