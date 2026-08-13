from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from agents.general_agent import general_agent

class AgentState(TypedDict):
    question: str
    answer: str
    route: str
    image: object

def supervisor(state: AgentState):

    if state["image"] is not None:
        return {
            "route": "vision"
        }

    question = state["question"].lower()

    rag_keywords=[
        "documets",
        "pdf",
        "paper",
        "report",
        "according to",
        "according",
        "manual",
        "file"
    ]

    if any(word in question for word in rag_keywords):
        route = "rag"
    
    else:
        route="general"

    return {
        "route" : route
    }

def general_node(state: AgentState):
    answer = general_agent(state["question"])

    return {
        "answer":answer
    }

def rag_node(state: AgentState):
    
    answer  = rag_agent(
        state["question"]
    )

    return {
        "answer" : answer
    }

def route_agent(state: AgentState):

    return state["route"]

def vision_node(state):
    answer = vision_agent(
        state["image"],
        state["question"]
    )

    return {"answer": answer}

builder = StateGraph(AgentState)

builder.add_node("supervisor", supervisor)
builder.add_node("general", general_node)
builder.add_node("rag", rag_node)
builder.add_node("vision", vision_node)



builder.add_edge(START, "supervisor")

builder.add_conditional_edges(
    "supervisor",
    route_agent,
    {
        "general" : "general",
        "rag" : "rag",
        "vision": "vision"
    }
)


builder.add_edge("general",END)
builder.add_edge(
    "rag",
    END
)



graph = builder.compile()