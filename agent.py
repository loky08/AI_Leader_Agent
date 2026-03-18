from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from config import config
from prompts import SYSTEM_PROMPT, build_prompt


def load_vectorstore():
    embeddings = OpenAIEmbeddings(
        model=config.EMBEDDING_MODEL,
        openai_api_key=config.OPENAI_API_KEY
    )

    vectorstore = FAISS.load_local(
        config.FAISS_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vectorstore


def retrieve_docs(query):
    vectorstore = load_vectorstore()
    docs = vectorstore.similarity_search(query, k=4)

    context = "\n\n".join([doc.page_content for doc in docs])
    return context


def ask_question(query):
    context = retrieve_docs(query)

    llm = ChatOpenAI(
        model=config.LLM_MODEL,
        temperature=0,
        openai_api_key=config.OPENAI_API_KEY
    )

    prompt = SYSTEM_PROMPT + build_prompt(context, query)

    response = llm.invoke(prompt)

    return response.content


if __name__ == "__main__":
    print("🤖 AI Leadership Agent Ready!")
    print("Type 'exit' to quit\n")

    while True:
        query = input("Ask your question: ")

        if query.lower() == "exit":
            break

        answer = ask_question(query)
        print("\n📌 Answer:\n", answer)