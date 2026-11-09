import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

from pydantic import BaseModel

class TicketInfo(BaseModel):
    name: str
    device: str
    issue: str
    contact: str
    email: str

schema=TicketInfo.model_json_schema()

response_format={
    "type": "json_object"
}

system_message = {"role": "system", "content": f"You are a helpful assistant that extracts information from user tickets. The expected output should be in the following JSON format: {schema}"}

model="openai/gpt-oss-120b"
role="user"
text="Hey my name is naman and my device redmi phone is not working properly. my contact is 1234567890. please help me to fix it. also my email is abc@gmail.com"
prompt=f"""hey this is user ticket extract important information from it please and give it to me {text}"""
message = {"role": role, "content": prompt}

messages = [system_message, message]

response= client.chat.completions.create(model=model, messages=messages, response_format=response_format)
answer = response.choices[0].message.content
print (answer)

ticket = TicketInfo.model_validate_json(answer)
print(ticket.name)