import shutil
import os 
from dotenv import dotenv_values
from langchain_text_splitters import ( MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter)
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma


# Load API key
config = dotenv_values(".env")
api_key = config["OPENAI_API_KEY"]


# Read resume
with open("data/M_Resume.md", "r", encoding="utf-8") as file:
    text = file.read()

headers_to_split_on = [
    ("##", "section")
]

markdown_splitter = MarkdownHeaderTextSplitter(
    headers_to_split_on=headers_to_split_on,
    strip_headers=False
)

sections = markdown_splitter.split_text(text)


chunk_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

final_chunks = []


for section in sections:

    section_name = section.metadata.get("section")

    if section_name == "Projects":

        project_names = [
            "Library Management System",
            "ResearchIQ",
            "Real-Time Olympic Data Analysis & Medal Prediction Platform"
        ]

        project_parts = []

        current_project = None
        current_text = []

        for line in section.page_content.splitlines():

            found_project = None

            for project in project_names:
                if project in line:
                    found_project = project
                    break

            if found_project:

                if current_project is not None:
                    project_parts.append(
                        (current_project, "\n".join(current_text))
                    )

                current_project = found_project
                current_text = [line]

            else:
                current_text.append(line)

        if current_project is not None:
            project_parts.append(
                (current_project, "\n".join(current_text))
            )

        
        for project_name, project_text in project_parts:

            project_document = section.model_copy()

            project_document.page_content = project_text

            project_document.metadata["project"] = project_name

            project_chunks = chunk_splitter.split_documents(
                [project_document]
            )

            final_chunks.extend(project_chunks)

    else:

        section_chunks = chunk_splitter.split_documents(
            [section]
        )

        final_chunks.extend(section_chunks)


print("Final chunks:", len(final_chunks))


embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=api_key
)

if os.path.exists("chroma_db"):
    shutil.rmtree()
    
vector_store = Chroma(
    collection_name="resume_collection",
    embedding_function=embeddings,
    persist_directory="chroma_db"
)


vector_store.add_documents(final_chunks)

print("Documents added to ChromaDB")