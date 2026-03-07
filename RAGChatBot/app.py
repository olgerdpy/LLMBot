from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains.retrieval import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_gigachat import GigaChat

from RAGChatBot.LLM.gigachat import GigaChatBot
from RAGChatBot.data_loaders.pdf_loader import pdf_loader
from RAGChatBot.embeddings.vector_storage import VectorStorage
from settings import Settings

settings = Settings()

def main():
    doc_path = "/Users/karaban/PythonProjects/LLMbot/RAGChatBot/data/tech_docs_refr.pdf"
    model_version = "GigaChat-Pro"

    model = GigaChat(
            credentials=settings.auth_key.get_secret_value(),
            scope=settings.scope.get_secret_value(),
            model=model_version,
            verify_ssl_certs=False)

    doc_file = pdf_loader(doc_path, 1000, 200)

    vector_db = VectorStorage(settings.auth_key).get_storage(doc_file)

    system_prompt = """
    От тебя требуется ответить на вопрос пользователя и использованием данных из документа
    Отвечай в 2-3 не длинных предложения
    Вот часть документа как контекст для ответа: {context}
    """

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}")
    ])
    retriever = vector_db.as_retriever()
    question_answer_chain = create_stuff_documents_chain(model, prompt)
    chain = create_retrieval_chain(retriever, question_answer_chain)

    # question = "Какие языки перечислены в инструкции?"
    question = "Что нужно сделать чтобы продукты сохранили аромат, цвет, влагу и свежесть?"

    answer = chain.invoke({"input": question})["answer"]

    print(answer)


if __name__ == "__main__":
    main()