from openapi import OpenAI
from dotenv import load_dotenv

load_dotenv()

print("Mi primer agente de IA")

client = OpenAI()

response = client.responses.create(
    model="",
    input=""
)