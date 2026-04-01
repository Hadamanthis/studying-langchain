"""
    Exemplo do Claude de como funcionam os graphs.
"""

from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class State(TypedDict):
    number: int

def double(state: State) -> State:
    return {"number": state["number"] * 2}

graph = StateGraph(State)

graph.add_node("double", double)

graph.add_edge(START, "double")
graph.add_edge("double", END)

app = graph.compile()

result = app.invoke({"number": 5})

print(result)