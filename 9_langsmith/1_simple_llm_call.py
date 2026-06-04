from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

os.environ['LANGCHAIN_PROJECT'] = 'Langgraph_demo'

load_dotenv()

# Simple one-line prompt
prompt = PromptTemplate.from_template("{question}")

model = init_chat_model(
    model="qwen2.5:1.5b",  # exact name from `ollama list`
    model_provider="ollama",
    temperature=0.7,
)
parser = StrOutputParser()

# Chain: prompt → model → parser
chain = prompt | model | parser

# Run it
result = chain.invoke({"question": "What is the capital of Peru?"})
print(result)
