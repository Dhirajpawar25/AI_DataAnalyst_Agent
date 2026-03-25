"""Configuration management for AI Data Analyst."""
import os
from dataclasses import dataclass


@dataclass
class Config:
    """Application configuration."""
    
    # LLM Configuration
    LLM_MODEL: str = os.getenv("LLM_MODEL", "mistral")
    LLM_TIMEOUT: int = int(os.getenv("LLM_TIMEOUT", "120"))
    
    # File Configuration
    MAX_FILE_SIZE_MB: int = int(os.getenv("MAX_FILE_SIZE_MB", "100"))
    ALLOWED_FILE_TYPES: tuple = ("csv",)
    
    # Data Configuration
    DEFAULT_PREVIEW_ROWS: int = 5
    DEFAULT_DESCRIBE_STATS: str = "all"
    
    # App Configuration
    APP_TITLE: str = "📊 AI Data Analyst Agent"
    APP_PAGE_TITLE: str = "AI Data Analyst"
    APP_LAYOUT: str = "wide"
    
    # Logging Configuration
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", "app.log")
    
    @classmethod
    def validate(cls) -> None:
        """Validate configuration."""
        max_size = cls.MAX_FILE_SIZE_MB
        if max_size <= 0:
            raise ValueError("MAX_FILE_SIZE_MB must be positive")
        
        if cls.LLM_TIMEOUT <= 0:
            raise ValueError("LLM_TIMEOUT must be positive")


# Create config instance
config = Config()
