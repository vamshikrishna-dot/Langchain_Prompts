from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")
topic=input("topic")
#template 1
template1=PromptTemplate(
    template='Write a 5 lines of the topic:{topic}',
    input_variables=['topic']
)

#tmeplate 2
template2=PromptTemplate(
    template='write the 1 line summary of the text {text}',
    input_variables=['text']
)

parser=StrOutputParser()

chain = template1|model|parser|template2|model|parser
result=chain.invoke({'topic':topic})
print(result)