import os

from langchain.chat_models import init_chat_model

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langsmith import traceable
from langchain_core.runnables import RunnableLambda


os.environ['LANGCHAIN_PROJECT'] = 'sequential_chain_demo'
load_dotenv()
@traceable(name="sayhifn")
def sayhi(inputs):
    print("hi")
    return inputs

sayhi = RunnableLambda(sayhi)


prompt1 = PromptTemplate(
    template='Generate a detailed report on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a 5 pointer summary from the following text \n {text}',
    input_variables=['text']
)

model = init_chat_model(
    model="qwen2.5:1.5b",  # exact name from `ollama list`
    model_provider="ollama",
    temperature=0.7,
)

parser = StrOutputParser()

chain = sayhi | prompt1 | model | parser | prompt2 | model | parser 

# HOW TO ADD CUSTOM METADATA AND TAGS IN LANGSMITH
config = {
    'tags' : ['llm_app','report_generation','summary'],
    'metadata' :{
        'model' : 'qwen2.5:1.5b',
        'parser': 'StrOutputParser'
    }
}

result = chain.invoke({'topic': 'adolf hitler a forgoten hero'},config)

print(result)
