from assistant import create_embedding,ask_assistant
from pathlib import Path
from mcp_client import *
import numpy as np

#  Reads all .txt files from the data folder and stores their filenames and contents in a dictionary.
def fetch_documents():
    documents = {}
    folder = Path("data")
    
    for file in folder.glob("*.txt"):
        documents[file.name] = file.read_text(encoding="utf-8")
    return documents    


# Calculates the cosine similarity between two embedding vectors. 
def cosine_similarity(input1,input2):
    v1 = np.array(input1)
    v2 = np.array(input2)
    
    return np.dot(v1,v2)/(np.linalg.norm(v1)* np.linalg.norm(v2))


# Generates and stores an embedding vector for each document in a dictionary.    
def generate_embedding_documents(documents):
        embedded_documents ={}
        for name,content in documents.items() :
            embedded_documents[name] = create_embedding(content)
        return embedded_documents

# Creates tool descriptions for the available tools and returns them as a formatted string.
def build_tool_descriptiion(tools):
    description = ""
    for tool in tools:
        description+= f"Tool: {tool.name}, Description: {tool.description}\n"
    return description;
   
       
# Plan which tool to use based on the user input and the available tools.
def planner(user_input,tools):
    tool_descriptions = build_tool_descriptiion(tools)
    prompt = f"""You are an AI planner.Available tools and their descriptions:
    {tool_descriptions},User input: {user_input},Which tool should be used?,just give the tool name and nothing else.""" 
    tool_name = ask_assistant([{"role":"user","content":prompt}])
    return tool_name.choices[0].message.content.strip()

# Generate response from the assistant based on the user input and tool results.
def generate_response(user_input, tool_result):
    prompt = f"""You are an AI assistant. User input: {user_input}, Tool result: {tool_result}, Generate a response based on the user input and the tool result."""
    response = ask_assistant([{"role":"user","content":prompt}])
    return response.choices[0].message.content.strip()     