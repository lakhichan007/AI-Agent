from assistant import create_embedding
from pathlib import Path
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