import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)
system_prompt = "You are a helpful assistant that helps users with their questions and problems. You provide clear and concise answers to the best of your ability."
user_input = input("What is happening today? ")

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": user_input}
]

response = client.chat.completions.create(model="gpt-4o", messages=messages)
print(response.choices[0].message.content)