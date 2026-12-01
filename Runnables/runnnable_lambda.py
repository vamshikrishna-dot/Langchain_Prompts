from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough,RunnableLambda
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
#Load the API KEY
load_dotenv()

#Define the model
model=ChatOpenAI(model='gpt-6-luna')

#create a parser for output
parser=StrOutputParser()


#define a function for the wordcount of the joke
def word_count(text):
    return len(text.split())

#prompt1 for joke
Joke=PromptTemplate(
    template='write a joke about {topic}',
    input_variables=['topic']
)

joke_gen=RunnableSequence(Joke|model|parser)

# runnable parallel for passthrough and sequnce
parallel=RunnableParallel({
    "joke" : RunnablePassthrough(),
    'word_count': RunnableLambda(word_count)
})

#sequence chain
seq=RunnableSequence(joke_gen|parallel)

#invoke the chain
result= seq.invoke({'topic': 'school'})

print(result)