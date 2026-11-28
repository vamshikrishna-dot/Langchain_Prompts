from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

# load api key
load_dotenv()

#model
model=OpenAIEmbeddings(model="text-embedding-3-small",dimensions=15)

#document
document =["My name is Vamshi",
           "My name is Vishal",
           "My name is karthik"]
#send the query
result = model.embed_documents(document)

print(str(result))