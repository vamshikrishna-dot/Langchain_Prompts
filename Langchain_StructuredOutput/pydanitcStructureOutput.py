from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from typing import Annotated
from pydantic import BaseModel,Field
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='gpt-6-luna')

class Player(BaseModel):
    name: Annotated[str, Field(..., description="Player Name")]
    age: Annotated[int, Field(..., description="Player age")]
    runs: Annotated[int, Field(..., description="Player total runs in his career")]

parser=PydanticOutputParser(pydantic_object=Player)
    
#template
template=PromptTemplate(
    template='give the information of player in 2 sentences{player},{format_instructions}',
    input_variables=['player'],
    partial_variables={'format_instructions': parser.get_format_instructions()})

chain = template|model|parser
result=chain.invoke({
    'player': "Virat"
})
print(result)


