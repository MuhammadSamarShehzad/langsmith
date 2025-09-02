from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Simple one-line prompt
prompt = PromptTemplate.from_template("{question}")

model = ChatOpenAI(
    openai_api_key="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",
    openai_api_base="https://openrouter.ai/api/v1",
    model="qwen/qwen3-30b-a3b:free"
)

parser = StrOutputParser()

config = {
    'run_name': 'immi'
}

# Chain: prompt → model → parser
chain = prompt | model | parser

# Run it
result = chain.invoke({"question": "Who is Imran Khan? Tell me in one sentence that represents his struggle"}, config = config)
print(result) 