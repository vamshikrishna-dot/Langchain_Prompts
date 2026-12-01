from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
#Load the API KEY
load_dotenv()

#Define the model
model=ChatOpenAI(model='gpt-6-luna')

#Define the prompt template
prompt=PromptTemplate(
    template='write a joke about {topic}',
    input_variables=['topic']
)

#Parser for output
parser=StrOutputParser()

#Initiate a Runnablesequence 
sequnce_chain=RunnableSequence(prompt,model,parser)

#invoke the chain 
result = sequnce_chain.invoke({'topic':'cricket'})

print(result)