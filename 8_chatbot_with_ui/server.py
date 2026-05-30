

from typing import Annotated, TypedDict

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from langgraph.graph.state import StateGraph,START,END 
from langgraph.checkpoint.memory import InMemorySaver  
load_dotenv()


# model = init_chat_model(
#     model="gemini-2.5-flash",  # ← correct format
#     model_provider="google_genai",
#     temperature=0.7,
#     max_output_tokens=500,
# )

model = init_chat_model(
    model="qwen2.5:1.5b",        # exact name from `ollama list`
    model_provider="ollama",
    temperature=0.7,)

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage],add_messages]


# node fn 
def ChatNode(state: ChatState)->ChatState:
    msg = state["messages"]
    res = model.invoke(msg)
    return {"messages":res}

# memory
checkpoint = InMemorySaver()

# make graph
graph = StateGraph(ChatState)

graph.add_node('chat_node',ChatNode)
graph.add_edge(START,'chat_node')
graph.add_edge('chat_node',END)

chatbot = graph.compile(checkpoint)
