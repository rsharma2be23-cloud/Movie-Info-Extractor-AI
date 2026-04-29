#convert our given text to vector embeddings which can be be understood by computer

from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

texts = [
    "Hello this is Rayan Sharma",
    "Hello your name is public",
    "i am learning generative ai"
]

vector = embeddings.embed_documents(texts)# for documents

print(vector)
