import os
from typing import cast
from langchain_core.messages import HumanMessage
from server import chatbot, retrive_all_thred_ids
import streamlit as st
from utility import AvailableRoles, ChatSchema, generate_thread_id
# -----------------------------------------------------------------------

os.environ["LANGCHAIN_PROJECT"] = "streamlit chatbot"


def clear_chat():
    st.session_state["thread_id"] = generate_thread_id()
    add_thread(st.session_state["thread_id"])
    st.session_state["msg_history"] = []


def add_thread(thread_id):
    if thread_id not in st.session_state["chat_threads"]:
        st.session_state["chat_threads"].append(thread_id)

        st.session_state["thread_to_title"].append(
            {"thread_id": thread_id, "title": "New Chat"}
        )


def load_chat_history(thread_id):
    state = chatbot.get_state(config={"configurable": {"thread_id": thread_id}}).values
    return state.get("messages", [])


# -----------------------------------------------------------------------
if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = generate_thread_id()

if "chat_threads" not in st.session_state:
    st.session_state["chat_threads"] = retrive_all_thred_ids()

if "thread_to_title" not in st.session_state:
    st.session_state["thread_to_title"] = []

# Load chat history for current thread from database
if "msg_history" not in st.session_state:
    history = load_chat_history(st.session_state["thread_id"])
    temp_history = []
    for msg in history:
        if isinstance(msg, HumanMessage):
            role = AvailableRoles.USER
        else:
            role = AvailableRoles.AI
        temp_history.append({"role": role, "content": msg.content})
    st.session_state["msg_history"] = temp_history

add_thread(st.session_state["thread_id"])

# ---------------------------------------------------------------------
# SIDEBAR

st.sidebar.title("LangGraph Chatbot")
if st.sidebar.button("New Chat"):
    clear_chat()
st.sidebar.header("Recents")

for thread_id in reversed(st.session_state["thread_to_title"]):
    if st.sidebar.button(thread_id["title"], key=thread_id["thread_id"]):
        st.session_state["thread_id"] = thread_id["thread_id"]
        history = load_chat_history(thread_id["thread_id"])

        temp_history = []
        for msg in history:
            if isinstance(msg, HumanMessage):
                role = AvailableRoles.USER
            else:
                role = AvailableRoles.AI
            temp_history.append({"role": role, "content": msg.content})

        st.session_state["msg_history"] = temp_history

# ---------------------------------------------------------------------
# TITLE
msg_history = cast(list[ChatSchema], st.session_state["msg_history"])
if not msg_history:
    st.markdown(
        """<h1 style="text-align: center; margin-top: 20vh; color: "#60a5fa";">
      LangGraph Chatboto
    </h1>""",
        unsafe_allow_html=True,
    )

user_input = st.chat_input("Enter your message", key="chat_input")
# show message

for msg in msg_history:
    with st.chat_message(msg["role"].value):
        st.markdown(msg["content"])  # markdown instead of text for formatting

if user_input:
    CONFIG = {
        "configurable": {"thread_id": st.session_state["thread_id"]},
        "run_name": "chat_turn",
        "metadata": {"thread_id": st.session_state["thread_id"]},
    }

    if not msg_history:
        st.session_state["thread_to_title"][-1]["title"] = user_input.strip()

    msg_history.append({"role": AvailableRoles.USER, "content": user_input})
    with st.chat_message(AvailableRoles.USER.value):
        st.markdown(user_input)

    # res = chatbot.invoke({"messages": [HumanMessage(content=user_input)]}, CONFIG)
    # msg_history.append({"role": AvailableRoles.AI, "content": res["messages"][-1].content})

    # with st.chat_message('ai'):
    #     st.text(res["messages"][-1].content)

    # FOR STREAMING RESPONCES
    with st.chat_message("ai"):
        ai_response = st.write_stream(
            msg_chunk.content
            for msg_chunk, metadata in chatbot.stream(
                {"messages": [HumanMessage(content=user_input)]},
                CONFIG,
                stream_mode="messages",
            )
        )
    msg_history.append({"role": AvailableRoles.AI, "content": ai_response})

    st.balloons()
