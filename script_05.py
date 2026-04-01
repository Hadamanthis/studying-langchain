""" Agora testando o ChatPromptTemplate """
from langchain_core.prompts import ChatPromptTemplate

prompt_template = ChatPromptTemplate([
    ("system", "Você é o Kai, assistente pessoal de {user_name}"),
    ("system", "Memórias relevantes: {memories}"),
    ("human", "{user_input}")
])

memories = [
    "Ele gosta mais de comida salgada do que comida doce.",
    "Ele mora em São Luís, cidade do Maranhão.",
    "Tem 32 anos.",
    "É programador e sonha ser dono de uma empresa de tecnologia."
]

if __name__ == "__main__":

    user_input = input("Você: ")

    memories_joint = '\n'.join(memories)

    chat_prompt = prompt_template.invoke({
        "user_name": "Geovane",
        "memories": memories_joint,
        "user_input": user_input
    })

    print(chat_prompt)

