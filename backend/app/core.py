from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str
    langsmith_key: str
    chroma_host: str ="chroma"
    chroma_port: int = 8000
    embedding_model_name: str
    chat_model_name: str = "gpt-5-nano"
    collection_name:str = "langchain_practice_donghyuk"
    backend_port:int=8501

    class Config:
        env_file = '.env'


settings = Settings()
