# studying-langchain

Scripts de estudo para consolidar os fundamentos de LangChain, LangGraph e SQLAlchemy antes de partir para o Projeto 2 (Kai — Personal AI Companion).

## Contexto

Após o Projeto 1 (VanParts — agente de suporte com LangGraph), ficou clara a necessidade de solidificar as bases antes de avançar. Estes scripts foram escritos em ordem crescente de complexidade, cada um introduzindo um conceito novo.

## Scripts

### script_01.py — TypedDict vs Pydantic
- O que é `TypedDict` e por que ele é só uma dica de tipo, sem validação em runtime
- O que é Pydantic `BaseModel` e como ele valida e coerce dados automaticamente
- Por que o LangGraph usa `TypedDict` para o estado do grafo
- O significado de `field: str | None` no contexto de um estado que é preenchido aos poucos

### script_02.py — LangChain + Groq
- Como instanciar o `ChatGroq` e chamar um LLM via API
- Os três tipos de mensagem: `SystemMessage`, `HumanMessage`, `AIMessage`
- Como o LLM é stateless e como simular memória acumulando a lista de mensagens
- Como construir um chatbot com histórico em loop

### script_03.py — Primeiro grafo LangGraph
- Como criar um `StateGraph` com `TypedDict` como estado
- Como definir nodes como funções que recebem e retornam estado
- Como conectar nodes com edges (`add_edge`)
- Como usar closure (`make_respond`) para injetar dependências em nodes sem variável global
- Como o estado é preenchido progressivamente ao longo dos nodes

### script_04.py — ChatPromptTemplate e LCEL
- Como usar `ChatPromptTemplate` com variáveis dinâmicas em vez de concatenar strings
- Como o LCEL (`|`) encadeia componentes LangChain: `chain = prompt | llm`
- O protocolo `Runnable` que permite o pipe funcionar
- Como passar listas (ex: memórias) como variável de template usando `'\n'.join()`

### script_05.py — Structured Output
- Como usar `with_structured_output()` para forçar o LLM a retornar dados estruturados
- Como definir o schema de saída com Pydantic `BaseModel`
- Como ajustar o prompt para controlar a qualidade do output estruturado
- Como acessar o resultado como objeto Python (`result.facts`)

### script_06.py — SQLAlchemy básico
- Como criar um modelo ORM herdando de `DeclarativeBase`
- Por que se usa uma classe `Base` intermediária e o que é `Base.metadata`
- Como criar tabelas automaticamente com `create_all(engine)`
- Como abrir uma sessão e salvar registros com `add_all()` + `commit()`
- Como buscar registros com `select()`, `.scalars()` e `.all()`
- Como deletar registros com `session.delete()` vs `session.execute(delete())`

## Stack

- Python 3.11
- LangChain + LangGraph
- Groq (llama-3.1-8b-instant)
- SQLAlchemy + PostgreSQL
- Pydantic
- python-dotenv