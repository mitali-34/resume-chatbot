import os
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma


# Load API key
api_key = os.getenv("OPENAI_API_KEY")


# Embeddings
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=api_key
)


# ChromaDB
vector = Chroma(
    collection_name="resume_collection",
    embedding_function=embeddings,
    persist_directory="chroma_db"
)


# LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    api_key=api_key
)


def ask_resume(query: str):
    results = vector.similarity_search_with_score(
        query,
        k=10,
    )

    context = "\n\n".join(
        result.page_content
        for result, score in results
    )


    prompt = f"""
You are a resume assistant.

Answer the user's question using ONLY the information
provided in the resume context below.

If the answer is not present in the context,
say that the information is not available in the resume.

Do not invent or assume information.

Resume context:
----------------
{context}
----------------

User question:
{query}

Answer clearly and concisely.
"""

    response = llm.invoke(prompt)

    return response.content