from typing import cast
from langchain_core.messages import HumanMessage
from server import chatbot, retrive_all_thred_ids
import gradio as gr
from utility import AvailableRoles, ChatSchema, generate_thread_id


# -----------------------------------------------------------------------

def load_chat_history(thread_id):
    state = chatbot.get_state(config={"configurable": {"thread_id": thread_id}}).values
    return state.get("messages", [])


def parse_history(history): 
    temp_history = []
    for msg in history:
        if isinstance(msg, HumanMessage):
            role = AvailableRoles.USER
        else:
            role = AvailableRoles.AI
        temp_history.append({"role": role.value, "content": msg.content})
    return temp_history


def get_all_thread_titles(thread_to_title):
    return [(t["title"], t["thread_id"]) for t in reversed(thread_to_title)]


def clear_chat(chat_threads, thread_to_title):
    new_thread_id = generate_thread_id()
    if new_thread_id not in chat_threads:
        chat_threads.append(new_thread_id)
        thread_to_title.append({"thread_id": new_thread_id, "title": "New Chat"})
    return (
        new_thread_id,
        chat_threads,
        thread_to_title,
        [],  # clear chatbot history
        gr.update(choices=get_all_thread_titles(thread_to_title)),
    )


def load_thread(thread_id_selected, chat_threads, thread_to_title):
    history = load_chat_history(thread_id_selected)
    parsed = parse_history(history)
    gradio_history = [(m["content"], None) if m["role"] == AvailableRoles.USER.value else (None, m["content"]) for m in parsed]
    # Convert to list of [user, assistant] tuples for gr.Chatbot
    converted = []
    i = 0
    while i < len(parsed):
        if parsed[i]["role"] == AvailableRoles.USER.value:
            user_msg = parsed[i]["content"]
            ai_msg = parsed[i + 1]["content"] if i + 1 < len(parsed) and parsed[i + 1]["role"] == AvailableRoles.AI.value else None
            converted.append((user_msg, ai_msg))
            i += 2 if ai_msg else 1
        else:
            converted.append((None, parsed[i]["content"]))
            i += 1
    return thread_id_selected, converted


def respond(user_input, chatbot_history, thread_id, chat_threads, thread_to_title):
    if not user_input.strip():
        yield chatbot_history, thread_id, chat_threads, thread_to_title, gr.update()
        return

    CONFIG = {"configurable": {"thread_id": thread_id}}

    # Set title to first message
    for entry in thread_to_title:
        if entry["thread_id"] == thread_id and entry["title"] == "New Chat":
            entry["title"] = user_input.strip()
            break

    # Add user message to history immediately
    chatbot_history = chatbot_history + [(user_input, None)]
    yield chatbot_history, thread_id, chat_threads, thread_to_title, gr.update(choices=get_all_thread_titles(thread_to_title))

    # Stream AI response
    ai_response = ""
    for msg_chunk, metadata in chatbot.stream(
        {"messages": [HumanMessage(content=user_input)]},
        CONFIG,
        stream_mode="messages",
    ):
        ai_response += msg_chunk.content
        updated_history = chatbot_history[:-1] + [(user_input, ai_response)]
        yield updated_history, thread_id, chat_threads, thread_to_title, gr.update(choices=get_all_thread_titles(thread_to_title))


# -----------------------------------------------------------------------
# Initialize state

initial_thread_id = str(generate_thread_id())
# initial_chat_threads = retrive_all_thred_ids()
initial_chat_threads = [str(tid) for tid in retrive_all_thred_ids()]
if initial_thread_id not in initial_chat_threads:
    initial_chat_threads.append(initial_thread_id)

initial_thread_to_title = [{"thread_id": tid, "title": "New Chat"} for tid in initial_chat_threads]

initial_history = load_chat_history(initial_thread_id)
initial_parsed = parse_history(initial_history)
initial_gradio_history = []
i = 0
while i < len(initial_parsed):
    if initial_parsed[i]["role"] == AvailableRoles.USER.value:
        user_msg = initial_parsed[i]["content"]
        ai_msg = initial_parsed[i + 1]["content"] if i + 1 < len(initial_parsed) and initial_parsed[i + 1]["role"] == AvailableRoles.AI.value else None
        initial_gradio_history.append((user_msg, ai_msg))
        i += 2 if ai_msg else 1
    else:
        initial_gradio_history.append((None, initial_parsed[i]["content"]))
        i += 1

# -----------------------------------------------------------------------
# GRADIO UI

with gr.Blocks(title="LangGraph Chatbot") as demo:

    # --- State ---
    thread_id_state = gr.State(initial_thread_id)
    chat_threads_state = gr.State(initial_chat_threads)
    thread_to_title_state = gr.State(initial_thread_to_title)

    with gr.Row():
        # --- Sidebar ---
        with gr.Column(scale=1, min_width=220):
            gr.Markdown("## 🤖 LangGraph Chatbot")
            new_chat_btn = gr.Button("➕ New Chat", variant="primary")
            gr.Markdown("### Recents")
            thread_selector = gr.Dropdown(
                label="",
                choices=get_all_thread_titles(initial_thread_to_title),
                value=None,
                interactive=True,
                allow_custom_value=False,
            )

        # --- Main Chat Area ---
        with gr.Column(scale=4):
            chatbot_ui = gr.Chatbot(
                value=initial_gradio_history,
                label="LangGraph Chatbot",
                height=550,
                show_label=False,
                placeholder="<h2 style='text-align:center; color:#FF4D00;'>LangGraph Chatbot</h2>",
            )
            with gr.Row():
                user_input = gr.Textbox(
                    placeholder="Enter your message",
                    show_label=False,
                    scale=9,
                    lines=1,
                    max_lines=5,
                    submit_btn=True,
                )

    # --- Event Handlers ---

    user_input.submit(
        fn=respond,
        inputs=[user_input, chatbot_ui, thread_id_state, chat_threads_state, thread_to_title_state],
        outputs=[chatbot_ui, thread_id_state, chat_threads_state, thread_to_title_state, thread_selector],
    ).then(fn=lambda: "", outputs=user_input)  # clear input after submit

    new_chat_btn.click(
        fn=clear_chat,
        inputs=[chat_threads_state, thread_to_title_state],
        outputs=[thread_id_state, chat_threads_state, thread_to_title_state, chatbot_ui, thread_selector],
    )

    thread_selector.change(
        fn=load_thread,
        inputs=[thread_selector, chat_threads_state, thread_to_title_state],
        outputs=[thread_id_state, chatbot_ui],
    )


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",  # bind to all interfaces — fixes WSL/remote
        server_port=3000,
        share=True,
        theme=gr.Theme.from_hub("gstaff/sketch")
    )