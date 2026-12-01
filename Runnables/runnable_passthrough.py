from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
#Load the API KEY
load_dotenv()

#Define the model
model=ChatOpenAI(model='gpt-6-luna')

#create a parser for output
parser=StrOutputParser()

#prompt1 for joke
Joke=PromptTemplate(
    template='write a joke about {topic}',
    input_variables=['topic']
)

#chain to generate chain
joke_gen=RunnableSequence(Joke|model|parser)

#prompt 2 for explanation of the joke
explain=PromptTemplate(
    template='write the explanation of the joke {text}',
    input_variables=['text']
)

#parallel for passthrough,sequence
parallel=RunnableParallel({
    "joke": RunnablePassthrough(),
    'explanation' : RunnableSequence(explain|model|parser)
    
})

#sequence for sequence and parallel
seq=RunnableSequence(joke_gen|parallel)

#invoke the chain
result=seq.invoke({'topic':'cricket'})

print(result)