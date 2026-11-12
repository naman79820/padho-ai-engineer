import os
from pathlib import Path
import re
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

model="qwen/qwen3.8-27b" 

def get_product_price(product_name):
    if product_name == "IPHONE 20":
        return 10000
    elif product_name == "IPHONE 21":
        return 20000
    else:
        return None

def calculator(calc):
    try:
        result = eval(calc)
        return result
    except Exception as e:
        return f"Error in calculation: {e}"

tools = {
    "get_product_price": get_product_price,
    "calculator": calculator
}

system_prompt = f"""
You are a helpful assistant that can perform calculations and provide product prices. You have access to the following tools:
actions:
- get_product_price: This tool takes a product name as input and returns its price
actions:
- calculator: This tool takes a mathematical expression as input and returns the result of the calculation

Here is some example usage of the tools:
User: What is the price of IPHONE 20?
assistant: You can use the get_product_price tool to find the price of IPHONE 20. The price is {get_product_price("IPHONE 20")}.
you can also calculate expressions using the calculator tool. For example, if you want to calculate 2 + 2, you can use the calculator tool and the result will be {calculator("2 + 2")}.

##never do
Don't use function like this(get_product_price(product = "IPHONE 20")) or calculator(calc = "2 + 2") in your response. Instead, use the tools provided above to get the information you need.

#FOLLOW THESE RULES:
- Always use the tools provided above to get the information you need.
- Never make up information or provide answers that are not based on the tools provided.
- Do not provide any information that is not related to the tools provided.
- do not invent any new tools or functions. Only use the tools provided above.
- do not assume anything about the product prices or calculations. Always use the tools provided to get accurate information.

#FORMAT:
- THOUGHT: WHAT you need to do
- Action: tool_name(argument)


Follow these steps:
- Use one tool at a time to get the information you need.
- After writing an action stop immediately
- wait until you receive the result of the action before proceeding to the next step.
- then decide your next action based on the result you received.
- repeat this process until you have the final answer to the user's question.

when finished:
give the final answer only like this FINISHED ANSWER: final answer After you have completed all the necessary steps and obtained the required information using the tools provided.
"""

prompt = f""" hey i am thinking to buy iphone 20 and i want to know the price of it. Can you help me with that? and i have 50000rs so how much money will be left after buying the iphone 20?"""

def run_agent(question):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question}
    ]

    for steps in range(5):

        print("/n----------")
        print(f"Step {steps + 1}:")
        print("----------")
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0
        )
        answer = response.choices[0].message.content
        print (answer)

        if "FINISHED ANSWER:" in answer:
            break

        ##find the action
        match = re.search(r"Action: (\w+)\((.*?)\)", answer)

        if match:

            tool_name = match.group(1)
            tool_input = match.group(2)
            tool_input = tool_input.strip()
            tool_input = tool_input.strip('"')

            if tool_name in tools:
                tool = tools[tool_name]

                observation = tool(tool_input)

            else:

                observation= "Tool not Found"

            print ("Observation",observation)

            messages.append({
                "role": "assistant",
                "content": answer

            
            })

            messages.append({
                "role": "assistant",
                "content": "observation: " + str(observation) 
            })
            time.sleep(5)



run_agent(prompt)




