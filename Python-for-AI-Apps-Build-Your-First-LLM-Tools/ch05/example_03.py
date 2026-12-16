import gradio as gr
from chat_session import ChatSession, stream_mock_reply

def respond(message: str, history: list[dict[str, str]], session: ChatSession):
    partial = ""
    for chunk in stream_mock_reply(session, message):
        partial += chunk
        yield partial, session

with gr.Blocks(title="SupportPulse Chat") as demo:
    session_state = gr.State(lambda: ChatSession(max_turns=6))
    gr.ChatInterface(
        fn=respond,
        additional_inputs=[session_state],
        additional_outputs=[session_state],
    )

if __name__ == "__main__":
    demo.launch()
