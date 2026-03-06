from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    deepseek_api_key: SecretStr = Field()
    client_id: SecretStr = Field()
    client_secret: SecretStr = Field()
    scope: SecretStr = Field()
    auth_key: SecretStr = Field()
    tavily_api_key: SecretStr = Field()



