from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

#load the api 
load_dotenv()

#define the embedding model
model = OpenAIEmbeddings(model="text-embedding-3-small",dimensions=20)

#create a document to embeddings
cricketers = ["Virat Kohli - India - Batsman - RCB", "Rohit Sharma - India - Batsman - MI", "Jasprit Bumrah - India - Bowler - MI", "Ben Stokes - England - All-rounder - CSK", "Pat Cummins - Australia - Bowler - SRH"]
doc_embed=model.embed_documents(cricketers)

#query of the user
query="who is rohith?"
query_embed=model.embed_query(query)

#check the similarity 
similarity=(cosine_similarity([query_embed],doc_embed))[0]
index,score=sorted(list(enumerate(similarity)),key=lambda x:x[1])[-1]

print(query)
print(cricketers[index])
print(score)