from langchain_openai import ChatOpenAI
from search import search_documents


PROMPT_TEMPLATE = """
CONTEXTO:
{contexto}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{pergunta}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""


def build_context(results):
    chunks = []

    for doc, score in results:
        chunks.append(doc.page_content)

    return "\n\n---\n\n".join(chunks)


def ask_llm(question: str):
    results = search_documents(question, k=10)

    context = build_context(results)

    prompt = PROMPT_TEMPLATE.format(
        contexto=context,
        pergunta=question
    )

    llm = ChatOpenAI(
        model="gpt-5-nano"
    )

    response = llm.invoke(prompt)

    return response.content


def main():
    print("Chat iniciado.")
    print("Digite 'sair' para encerrar.\n")

    while True:
        question = input("PERGUNTA: ")

        if question.lower() in ["sair", "exit", "quit"]:
            print("Encerrando...")
            break

        answer = ask_llm(question)

        print(f"RESPOSTA: {answer}\n")


if __name__ == "__main__":
    main()