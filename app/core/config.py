from typing import Literal

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    gemini_api_key: str
    tavily_api_key: str
    semantic_scholar_api_key: str = ""
    
    llm_provider: Literal["gemini", "mock"] = "gemini"
    scholar_provider: Literal["arxiv", "semantic_scholar"] = "arxiv"
    
    model_name: str = "gemini-3.5-flash-lite"
    embedding_provider: str = "local"
    embedding_model: str = "all-MiniLM-L6-v2"

    max_tokens: int = 4096 
    max_sources: int = 15
    max_retries: int = 3

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()