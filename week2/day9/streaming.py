import os
from dotenv import load_dotenv
from groq import Groq
from time import sleep


load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

model="openai/gpt-oss-120b"

prompt = " Explain how internet works in around 2000 words"

messages = [{"role": "user", "content": prompt}]

streams = client.chat.completions.create(model=model, messages=messages, stream=True)
# answer = streams.choices[0].message.content


# print("this is our answer",answer,"here is our token",streams.usage.total_tokens)


for chunk in streams:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)