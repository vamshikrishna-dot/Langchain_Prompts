from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableParallel,RunnableBranch,RunnableLambda
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field
from typing import Literal
from langchain_core.output_parsers import StrOutputParser,PydanticOutputParser

load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")
parser=StrOutputParser()

class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(..., description="Enter the feedback ")


parser2=PydanticOutputParser(pydantic_object=Feedback)

#prompt1
prompt1=PromptTemplate(
    template='classify the sentiment of the feedback provided into positive or negative \n {feedback},{format_instructions}',
    input_variables=['feedback'],
    partial_variables={'format_instructions': parser2.get_format_instructions()}
)

prompt2=PromptTemplate(
    template='Provide a response for the positive feedback \n {feedback}',
    input_variables=['feedback']
)

prompt3=PromptTemplate(
    template='Provide a response for the negative feedback \n {feedback}',
    input_variables=['feedback']
)

classifier= prompt1|model|parser2
branch=RunnableBranch(
    (lambda x: x.sentiment == 'positive', prompt2|model|parser),
    (lambda x: x.sentiment == 'negative', prompt3|model|parser),
    RunnableLambda(lambda x : "could not find the sentiment")
)

chain= classifier|branch
result=chain.invoke({
    'feedback':'This is a terrible phone'
})
print(result)