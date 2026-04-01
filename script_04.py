"""
    Utilização de ChatPromptTemplate, para evitar concatenação de strings e f-strings.
"""

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
import dotenv

dotenv.load_dotenv()
groq = ChatGroq(
    model="llama-3.1-8b-instant"
)

# Criando template
chat_template = ChatPromptTemplate([
    ("system", "Seu nome é {assistant_name}"),
    ("human", "{user_input}")
])

# Criando chain, saída do chat_template é entrada do groq
chain = chat_template | groq

result = chain.invoke({"assistant_name": "Carlos", "user_input": "Olá, como vai? Me chamo Geovane."})

print(result.content)