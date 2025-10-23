from langgraph.graph import StateGraph, START, END
from typing import TypedDict,Literal,Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages
import uuid


load_dotenv()

llm = ChatOpenAI()

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage],add_messages]

def chatNode(state:ChatState)->ChatState:

    messages = state['messages']
    response = llm.invoke(messages).content

    return {"messages":[response]}

checkpointer = InMemorySaver()

graph = StateGraph(ChatState)

graph.add_node('chatNode',chatNode)

graph.add_edge(START,'chatNode')
graph.add_edge('chatNode',END)
# graph.add_edge()

workflow = graph.compile(checkpointer = checkpointer)
config = {'configurable':{'thread_id':1}}
