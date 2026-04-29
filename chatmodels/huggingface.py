import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint


# HF is open source llm accessing tool
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="gpt2",   # ✅ ALWAYS works
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"),
    max_new_tokens=100
)

print(llm.invoke("Tell me a joke about a computer scientist."))