from RAGChatBot.data_loaders.pdf_loader import pdf_loader
from RAGChatBot.embeddings.vector_storage import VectorStorage
from settings import Settings

settings = Settings()

def main():
    doc_path = "/Users/karaban/PythonProjects/LLMbot/RAGChatBot/data/tech_docs_refr.pdf"

    doc_file = pdf_loader(doc_path, 1000, 200)

    vector_db = VectorStorage(settings.auth_key).get_storage(doc_file)

    question = "Какие языки перечислены в инструкции?"

    answer = vector_db.similarity_search(question, k = 4)

    print(answer)

if __name__ == "__main__":
    main()