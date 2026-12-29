from pathlib import Path

import anthropic
import streamlit as st

# Edit persona.txt to change the personality
BOT_NAME = "Jack"
PERSONALITY = (Path(__file__).parent / "persona.txt").read_text(encoding="utf-8")

MODEL = "claude-sonnet-5-6"

st.set_page_config(page_title=BOT_NAME, page_icon="🎮")
st.title(f"🎮 Chat with {BOT_NAME}")
st.caption("An AI chatbot, not a real person.")

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("Clear chat"):
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt := st.chat_input("Say something..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with client.messages.stream(
                model=MODEL,
                max_tokens=2048,
                system=PERSONALITY,
                messages=st.session_state.messages,
            ) as stream:
                reply = st.write_stream(stream.text_stream)
            st.session_state.messages.append(
                {"role": "assistant", "content": reply}
            )
        except anthropic.APIError as e:
            st.session_state.messages.pop()
            st.error(f"Something went wrong: {e}")
