from openai import OpenAI
from dotenv import load_dotenv
import os
from mcp_client import *
load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Sends the conversation messages to the LLM and generates an AI response.
def ask_assistant(messages):
    response = client.chat.completions.create(
        model=os.getenv("LLM_MODEL"),
        messages=messages   
    )
    return response

# Converts the given text or list of texts into numerical vector representations (embeddings).
def create_embedding(input):
    response = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=input   
    )
    return response.data[0].embedding

# connect to the MCP server and discover .

def main():
    client = connect_to_mcp()