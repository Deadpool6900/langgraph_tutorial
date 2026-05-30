from enum import Enum
from typing import TypedDict, cast

from langchain_core.messages import HumanMessage 
from server import chatbot
import streamlit as st


class AvailableRoles(Enum):
    USER = "user"
    AI = "ai"


class ChatSchema(TypedDict):
    role: AvailableRoles
    content: str


if "msg_history" not in st.session_state:
    st.session_state["msg_history"] = []


msg_history = cast(list[ChatSchema], st.session_state["msg_history"])
user_input = st.chat_input("Enter your message")

CONFIG = {'configurable': {'thread_id': 'thread-1'}}

# show message

if user_input:
    msg_history.append({"role": AvailableRoles.USER, "content": user_input})
    for msg in msg_history:
        with st.chat_message(msg["role"].value):
            st.text(msg["content"])

    # res = chatbot.invoke({"messages": [HumanMessage(content=user_input)]}, CONFIG)
    # msg_history.append({"role": AvailableRoles.AI, "content": res["messages"][-1].content})
    
    # with st.chat_message('ai'):
    #     st.text(res["messages"][-1].content)

# FOR STREAMING RESPONCES 
    with st.chat_message('ai'):
        ai_response = st.write_stream(
            msg_chunk.content for msg_chunk,metadata in chatbot.stream(
                {"messages": [HumanMessage(content=user_input)]}, CONFIG,
                stream_mode='messages'
            )
        )
    msg_history.append({"role": AvailableRoles.AI, "content": ai_response})

    st.balloons()

