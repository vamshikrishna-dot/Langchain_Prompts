from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")
user_input=input("Topic:")
parser=StrOutputParser()
template=PromptTemplate(
    template='give me 2 intersting facts of {user_input}',
    input_variables=["animal"]
)

chain=template|model|parser
result=chain.invoke({'user_input':user_input})
print(result.content)