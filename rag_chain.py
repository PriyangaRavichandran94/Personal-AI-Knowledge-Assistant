from langchain_ollama import ChatOllama
from utils.prompts import RAG_PROMPT


llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


def get_answer(question, vector_store):

    # Retrieve top 3 relevant chunks
    docs = vector_store.similarity_search(
        question,
        k=3
    )

    # Combine retrieved text
    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    # Create prompt
    prompt = RAG_PROMPT.format(
        context=context,
        question=question
    )

    # Ask Ollama
    response = llm.invoke(prompt)

    return response.content, docs