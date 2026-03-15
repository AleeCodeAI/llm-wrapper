from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr, Field
from functools import lru_cache

class LLMSettings(BaseSettings):
    """
    Pydantic model for API settings, loading from environment variables.
    """
    model_config = SettingsConfigDict(env_file=".env")

    OPENROUTER_API_KEY: SecretStr = Field(description="API key for OpenRouter, loaded from environment variable.")
    OPENROUTER_URL: str = Field(description="Base URL for OpenRouter API, loaded from environment variable.")

    TEMPERATURE: float = Field(default=0.7, description="Temperature setting for the API, default is 0.7.")
    MAX_TOKENS: int = Field(default=500, description="Maximum number of tokens for API responses, default is 500.")
    

@lru_cache
def get_llm_settings() -> LLMSettings:
    """
    Get the LLM settings, using caching to avoid reloading from environment variables multiple times.
    """
    return LLMSettings()

settings = get_llm_settings()
print(settings.OPENROUTER_URL)