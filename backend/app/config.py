# Centralized settings live here so deployment values can be changed without touching business logic.
from functools import lru_cache 
 
from pydantic_settings import BaseSettings, SettingsConfigDict 
 
 
class Settings(BaseSettings): 
    app_name: str = 'Axiom MOM Task Tracker API' 
    database_url: str = 'sqlite:///./axiom_mom.db'
    cors_origins: list[str] = ['*'] 
 
    model_config = SettingsConfigDict( 
        env_file='.env', 
        env_file_encoding='utf-8', 
        extra='ignore', 
    ) 
 
 
@lru_cache 
def get_settings() -> Settings: 
    return Settings()
