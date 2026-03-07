from typing import List
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_gigachat import GigaChatEmbeddings
from pydantic import SecretStr


class VectorStorage:
    def __init__(self, api_key: SecretStr):
        self._embeddings = GigaChatEmbeddings(
            credentials=api_key.get_secret_value(),
            verify_ssl_certs=False
        )
        self._storage = None

    def get_storage(self, documents: List[Document] ):
        self._storage = Chroma.from_documents(
            documents=documents,
            embedding=self._embeddings
        )
        return self._storage



