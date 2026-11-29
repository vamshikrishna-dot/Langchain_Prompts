from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated

load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")

#define a class for typed dict

class review(TypedDict):
    summary:str
    sentiment: Annotated[str,"Provide the sentiment in pos or neg or neutral"]

stru_output=model.with_structured_output(review)
result=stru_output.invoke("Waited 45 minutes just to get our drinks, and when the food finally came out, my order was cold and missing a side. Our server seemed overwhelmed and barely checked on us. The place looked clean, so I wanted to like it, but the service really let us down tonight")

print(result)