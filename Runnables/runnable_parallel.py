from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
#Load the API KEY
load_dotenv()

#Define the model
model=ChatOpenAI(model='gpt-6-luna')

#create a parser for output
parser=StrOutputParser()

#Define the prompt template
prompt=PromptTemplate(
    template='create a tweet about {topic}',
    input_variables=['topic']
)

#define the other runnable prompt
prompt2=PromptTemplate(
    template='create a instgram post about {topic}',
    input_variables=['topic']
)

#create the chain 
parallel_chain=RunnableParallel({
    'tweet': RunnableSequence(prompt|model|parser),
    'instagram': RunnableSequence(prompt2|model|parser)
})

#invoke the chain
result=parallel_chain.invoke({'topic': 'cricket'})

print(result)