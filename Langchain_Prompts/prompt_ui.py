from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate 

load_dotenv()

model = ChatOpenAI(model="gpt-6-luna")

st.header('Cric Info Tool')

player_input=st.selectbox( "SELECT PLAYER",
    ["Virat Kohli","Rohith Sharma","Shubman Gill"])

career_info=st.selectbox("SELECT CAREER",
    ["T20","ODI","TEST CRICKET"]
)

type_info=st.selectbox("SELECT SKILL",
    ["Batting","Bowling","Feilding"])


temp=PromptTemplate(template="""Summaerize the player info "{player_input}",
                                Player career:{career_info},
                                fields in their career:{type_info},
                                if user provides incorrecrt input say so.""",
                    input_variables=["player_input","career_info","type_info"])

if st.button('summarize'):
    chain= temp|model
    result=chain.invoke({
        "player_input":player_input,
        "career_info":career_info,
        "type_info":type_info})
    st.write(result.content)