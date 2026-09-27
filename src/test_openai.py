import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key= os.getenv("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")

)
response = client.embeddings.create(
    model = "text-embedding-3-small",
    input= "Python developer with experience in Fastapi"
)

embedding = response.data[0].embedding

print("api is working ")
print("embedding dimensions:", len(embedding))
