import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

model="openai/gpt-oss-120b"
role="user"
# prompt="suggest me my food brand name"

prompts1 = "hello"
prompts2 = "suggest me my food brand name"
prompts3 = " write an essay on the importance of healthy eating habits in 200 words"

total_prompts = [prompts1, prompts2, prompts3]

for prompt in total_prompts:
    message= {"role": role, "content": prompt}

    messages=[message]

    response= client.chat.completions.create(model=model, messages=messages , max_tokens=100)
    answer = response.choices[0].message.content
    print (f"Prompt: {prompt}\n given_token: {response.usage.prompt_tokens}\n completion_token: {response.usage.completion_tokens}\n total_token: {response.usage.total_tokens}\n  finished_token:{response.choices[0].finish_reason}\n ")

# message_system = {"role": "system", "content": "You are a professional brand name suggested. so suggest one word only"}
# message = {"role": role, "content": prompt}

# messages = [message_system, message]

# response= client.chat.completions.create(model=model, messages=messages, temperature=2)
# answer = response.choices[0].message.content
# print (answer)