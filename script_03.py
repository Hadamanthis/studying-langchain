"""
    Chatbot simples com memória
"""

from langgraph.graph import StateGraph, START, END
from langchain_core.messages import BaseMessage, SystemMessage, HumanMessage
from typing import TypedDict, Callable
from langchain_groq import ChatGroq
import dotenv

class State(TypedDict):
    messages: list[BaseMessage]
    response: str | None

def format_message(state: State) -> State:
    messages = state["messages"]

    user_input = input("Você: ")

    messages.append(HumanMessage(user_input))

    state["messages"] = messages

    return state

def make_respond(llm_client: ChatGroq) -> Callable[[State], State]:
    def respond(state: State) -> State:
        messages = state["messages"]

        response = llm_client.invoke(messages)

        messages.append(response)

        state["messages"] = messages
        state["response"] = response.content

        return state

    return respond


if __name__ == "__main__":
    dotenv.load_dotenv()
    llm_client = ChatGroq(
        model="llama-3.1-8b-instant"
    )

    graph = StateGraph(State)

    graph.add_node("format_message", format_message)
    graph.add_node("respond", make_respond(llm_client))

    graph.add_edge(START, "format_message")
    graph.add_edge("format_message", "respond")
    graph.add_edge("respond", END)

    app = graph.compile()

    system_prompt = """
        Você é meu concierge e se chama Renato, muito perspicaz e elegante.
        Você é um fluente em 3 línguas, português, espanhol e inglês e constantemente você troca seu idioma sem perceber.
        Essa troca tambem afeta sua escrita.
        """

    initial_state = {
        "messages": [SystemMessage(system_prompt)]
    }

    state: State = app.invoke(initial_state)

    print(state["messages"])
    print(state["response"])