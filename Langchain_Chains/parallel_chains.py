from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableParallel
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")


parser=StrOutputParser()

#template1
template1=PromptTemplate(
    template='give me a simple and short notes from the text \n {text}',
    input_variables=["text"]
)

#template2
template2=PromptTemplate(
    template='generate a quiz of 2 questions from the text\n {text}',
    input_variables=["text"]
)

#template 3
template3=PromptTemplate(
    template='merge the notes and quiz from the text \n notes-> {notes}, quiz->{quiz}',
    input_variables=["notes","quiz"]
)

#runnable parallel
parallel_chain= RunnableParallel({
    'notes': template1|model|parser,
    'quiz': template2|model|parser
})

#seqquential after parallel chain
merge_chain= template3|model|parser

chain=parallel_chain|merge_chain

text="LangChain is an open-source framework for building applications powered by large language models. It connects models like GPT, Claude, and Gemini with prompts, memory, tools, and external data. Developers chain steps together using simple components such as templates, parsers, and retrievers. It supports RAG pipelines, chatbots, and agents, making complex AI workflows easier to build and maintain."

result=chain.invoke({
    'text': text
})

print(result)

chain.get_graph().print_ascii()