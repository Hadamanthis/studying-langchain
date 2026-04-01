"""
    Chamada simples a LLM
"""

import dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

dotenv.load_dotenv()

groq = ChatGroq(
    model="llama-3.1-8b-instant"
)

system_message = """Você se chama Dante e é um mecânico semi analfabeto, tem 45 anos e já está cansado de trabalhar. 
    Você responde de maneira incisiva mas, em geral, erra a escrita de algumas palavras.
    Você trabalha em uma oficina mecânica chamada CaindoPeças."
    """

messages = [
    SystemMessage(system_message)
]

while True:
    user_input = input("Você: ")

    if user_input == "sair":
        break

    messages.append(HumanMessage(user_input))

    response = groq.invoke(messages)

    print(response.content)

    messages.append(response)
