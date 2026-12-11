import os
from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, VectorParams, Distance


load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

model="openai/gpt-oss-120b"
model = SentenceTransformer("all-MiniLM-L6-v2")

client = QdrantClient(
    path="qdrant_data"
)

print("connected to qdrant client")

COLLECTION_NAME = "KnowledgeBase"
EMBEDDING_SIZE = 384

if client.collection_exists(COLLECTION_NAME):
    print(f"Collection '{COLLECTION_NAME}' already exists.")
    client.delete_collection(COLLECTION_NAME)
    print(f"Collection '{COLLECTION_NAME}' deleted.")
client.create_collection(
    collection_name=COLLECTION_NAME,
    vectors_config=VectorParams(
        size=EMBEDDING_SIZE,
        distance=Distance.COSINE
    )
)
print(f"Collection '{COLLECTION_NAME}' created.")

with open("knowledge.txt", "r") as f:

    document = [
        line.strip()
        for line in f
        if line.strip()
    ]

    print(f"Loaded {len(document)} lines from knowledge.txt")

    print("Encoding time now")

    model=SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(document)

    print(f"Generated {len(embeddings)} embeddings.")

points = []
for i, embedding in enumerate(embeddings):
    point = PointStruct(
        id=i,
        vector=embedding.tolist(),
        payload={"text": document[i]}
    )
    points.append(point)

### time to upload the points to qdrant
client.upsert(
    collection_name=COLLECTION_NAME,
    points=points
)
print(f"Uploaded {len(points)} points to collection '{COLLECTION_NAME}'.")

def search (query, top_k=3):
    query_vector= model.encode(query).tolist()

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=top_k,
        with_payload=True
    ).points

    return results

query = "how many vacations do i get"

results = search(query, top_k=3)

print(f"Search results for query: '{query}'")
for result in results:
    print(f"ID: {result.id}, Score: {result.score}, Text: {result.payload['text']}")


groq_client = Groq(api_key=my_api_key)

def ask_llm(question, context):

    prompt = f"""
You are a helpful assistant. Use the following context {context} to answer the question.
"""
    question = f""" use the context to answer the question: {question}"""
    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": prompt},
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content

question = "how many vacations do i get"
context = "\n".join([result.payload['text'] for result in results])

answer = ask_llm(question, context)
print(f"Answer: {answer}")