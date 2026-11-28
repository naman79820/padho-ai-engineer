import os
from dotenv import load_dotenv
from groq import Groq
from time import sleep
import numpy as np
from sentence_transformers import SentenceTransformer


load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

model="openai/gpt-oss-120b"
model = SentenceTransformer("all-MiniLM-L6-v2")

def cosine_similarity(a , b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

v1 = "i have a dog"
v2 = "i have a pet dog"

e1 = model.encode(v1)
e2 = model.encode(v2)
print(cosine_similarity(e1, e2))
print(e1[:10])

