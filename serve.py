from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage,SystemMessage

from langserve import add_routes

import os

import dotenv
from dotenv import load_dotenv

load_dotenv()


groq_api_key=os.getenv("GROQ_API_KEY")
llm=ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=groq_api_key
)


generic_template="Translate the following into {language}."
prompt=ChatPromptTemplate(
     [(SystemMessage,generic_template),
    (HumanMessage,"{input}")]
)

parser=StrOutputParser()

chain=prompt|llm|parser


#App definition

app=FastAPI(
    title="Langchain Server",
    version="1.0",
    description="A simple API server using Langchain runnable interfaces")

add_routes(
    app,
    chain,
    path="/chain"
)

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app,host="localhost",port=8000)