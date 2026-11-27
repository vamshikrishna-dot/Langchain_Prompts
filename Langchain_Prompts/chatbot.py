from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage,SystemMessage,AIMessage
from dotenv import load_dotenv

load_dotenv()
model=ChatOpenAI(model="gpt-6-luna")

# to avoid model to forget previous history
history=[
    SystemMessage(content='you are a helpful AI assistant')
]
while True:
    user_input=input('You:')
    history.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break
    result=model.invoke(history)
    history.append(AIMessage(content=result.content))
    print("AI:",result.content)
    
    
print(history)