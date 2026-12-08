## Setup the initial requiremnts and dependensies.
import os
from dotenv import load_dotenv
load_dotenv()

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st


## Langsmith tracking..

os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_PROJECT"]=os.getenv("LANGCHAIN_PROJECT")

## prompt tamplate.

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are helpful assistant. so please give the more relevent and informative answer of asked question"),
        ("user","Question:{question}")
    ]
)

## Freame the streamlit interface.

st.title("Boliye Malik Kya seva karu Apke Liye")
input_text=st.text_input("Likhiye Khuch mai bata dunga sab..")

## Implement the ollama.
llm=ChatOllama(model="gemma3:1b")

output_parser=StrOutputParser()

## implement chain

chain= prompt|llm|output_parser

## Display the operation on the streamlit interface.

if input_text:
    st.write(chain.invoke({"question":input_text}))
