from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")
topic=input("Topic:")

parser=JsonOutputParser()

#template 1
template1=PromptTemplate(
    template='Write a 5 lines of the topic:{topic},{format_instructions}',
    input_variables=['topic'],
    partial_variables={'format_instructions':parser.get_format_instructions()}
)

chain = template1|model|parser
result=chain.invoke({'topic':topic})
print(result)