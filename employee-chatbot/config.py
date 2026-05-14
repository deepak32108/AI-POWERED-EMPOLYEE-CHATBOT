"""
Configuration file for Employee Chatbot
Modify these settings to customize the chatbot behavior
"""

import os
from typing import Optional


class Config:
    """Configuration class for the Employee Chatbot"""
    
    # Data Configuration
    DATA_PATH: str = "data/employees.csv"
    
    # Vector Database Configuration
    CHROMA_PERSIST_DIR: str = "./chroma_db"
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    # Text Splitting Configuration
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50
    
    # Retrieval Configuration
    RETRIEVAL_K: int = 3  # Number of documents to retrieve
    
    # LLM Configuration
    LLM_MODEL: str = "gpt-3.5-turbo"
    LLM_TEMPERATURE: float = 0.0
    MAX_TOKENS: int = 512
    
    # API Keys (loaded from environment variables)
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    HUGGINGFACE_API_TOKEN: Optional[str] = os.getenv("HUGGINGFACEHUB_API_TOKEN")
    
    # Application Configuration
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 7860
    SHARE_GRADIO: bool = False
    
    # Prompt Template
    PROMPT_TEMPLATE: str = """You are an helpful HR assistant chatbot that provides information about employees.
Use the following pieces of context to answer the question at the end.
If you don't know the answer, just say that you don't have that information, don't try to make up an answer.
Always be professional and respectful when discussing employee information.

Context: {context}

Question: {question}

Helpful Answer:"""
    
    # Alternative LLM Model (HuggingFace)
    ALTERNATIVE_LLM_MODEL: str = "google/flan-t5-large"
    
    @classmethod
    def get_config_summary(cls) -> str:
        """Get a summary of current configuration"""
        return f"""
Configuration Summary:
=====================
Data Path: {cls.DATA_PATH}
Embedding Model: {cls.EMBEDDING_MODEL}
LLM Model: {cls.LLM_MODEL}
Chunk Size: {cls.CHUNK_SIZE}
Retrieval K: {cls.RETRIEVAL_K}
OpenAI API Key: {'✅ Set' if cls.OPENAI_API_KEY else '❌ Not Set'}
App Host: {cls.APP_HOST}:{cls.APP_PORT}
        """


# Print configuration on import (optional)
if __name__ == "__main__":
    print(Config.get_config_summary())
