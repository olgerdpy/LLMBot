from langchain_gigachat import GigaChat
from pydantic import SecretStr


class GigaChatBot:
    def __init__(self, api_key: SecretStr, scope: SecretStr, model: str):
        client = GigaChat(
            credentials=api_key.get_secret_value(),
            scope=scope.get_secret_value(),
            model=model,
            verify_ssl_certs=False
        )
