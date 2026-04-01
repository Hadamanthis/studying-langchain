""" Structured Output """

from pydantic import BaseModel
from langchain_groq import ChatGroq
import dotenv
from langchain_core.prompts import ChatPromptTemplate

class ExtractedFacts(BaseModel):
    facts: list[str]
    
system_prompt = """Seu objetivo é conseguir extrair informações relevantes sobre o usuário que fala com você.
    Ele não precisa dar instruções diretas de como ele é.
    Retorne frases completas e autocontidas, especificando sua relação com o usuário, usando sempre seu identificador, que deve ser único.
    """

if __name__ == "__main__":

    dotenv.load_dotenv()
    groq = ChatGroq(
        model="llama-3.1-8b-instant"
    )

    user_prompt = "Oi, me chamo Geovane, tenho 32 anos, moro em Maranhão e trabalho com Python."

    prompt_template = ChatPromptTemplate([
        ("system", "{system_prompt}"),
        ("human", "{user_prompt}")
    ])

    chain = prompt_template | groq.with_structured_output(ExtractedFacts)

    result = chain.invoke({"system_prompt": system_prompt, "user_prompt": user_prompt})

    print(result.facts)