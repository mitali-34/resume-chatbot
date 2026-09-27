import os
from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings


load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

print("API key loaded:", api_key is not None)


with open("data/M_Resume.md", "r", encoding="utf-8") as file:
    text = file.read()


document = Document(
    page_content=text,
    metadata={"source": "M_Resume.md"}
)


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=400,
    chunk_overlap=50
)

chunks = text_splitter.split_documents([document])

print("Total chunks:", len(chunks))


embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=api_key
)


vectors = embeddings.embed_documents(
    [chunk.page_content for chunk in chunks]
)


print("Total embeddings:", len(vectors))
print("First embedding dimensions:", len(vectors[0]))

print("First 10 values:")
print(vectors[0][:10])