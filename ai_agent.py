
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=r"C:\req_match_openAI\.env")

print("API KEY FOUND:", os.getenv("OPENAI_API_KEY"))

from openai import OpenAI
client = OpenAI()


input_messages = [
    {
        "role": "user",
        "content": "Open a browser and search for an image of Emma Watson."
    }
]

tools = [
    {
        "type": "computer_use",
        "display_width": 1024,
        "display_height": 768,
        "environment": "browser"
    }
]

client = OpenAI()

response = client.responses.create(
    model="computer-use-preview",
    input=input_messages,
    tools=tools,
    reasoning={"generate_summary": "concise"},
    truncation="auto"
)

print(response.output)
