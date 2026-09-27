from dotenv import dotenv_values
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma


# Load API key
config = dotenv_values(".env")
api_key = config["OPENAI_API_KEY"]


# Embedding model
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=api_key
)

# Load ChromaDB
vector = Chroma(
    collection_name="resume_collection",
    embedding_function=embeddings,
    persist_directory="chroma_db"
)

# User question
query = "What projects has Mitali worked on?"


# Retrieve relevant project chunks
results = vector.similarity_search(
    query,
    k=3,
    filter={"section": "Projects"}
)


print("\nRelevant chunks:\n")

for i, result in enumerate(results):
    print(f"--- Result {i + 1} ---")
    print(result.page_content)
    print("Metadata:", result.metadata)
    print()