from pydantic_settings import BaseSettings
from decouple import config

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = config("DATABASE_URL", default="sqlite:///./uslawfirm.db")
    
    # API Keys
    GOOGLE_GEMINI_API_KEY: str = config("GOOGLE_GEMINI_API_KEY", default="")
    GROQ_API_KEY: str = config("GROQ_API_KEY", default="")
    COURTLISTENER_API_KEY: str = config("COURTLISTENER_API_KEY", default="")
    
    # JWT
    SECRET_KEY: str = config("SECRET_KEY", default="your-secret-key-change-in-production")
    ALGORITHM: str = config("ALGORITHM", default="HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = config("ACCESS_TOKEN_EXPIRE_MINUTES", default=30, cast=int)
    
    # CORS
    FRONTEND_URL: str = config("FRONTEND_URL", default="http://localhost:5173")
    
    # File Upload
    MAX_FILE_SIZE: int = config("MAX_FILE_SIZE", default=50000000, cast=int)
    UPLOAD_DIR: str = config("UPLOAD_DIR", default="uploads")
    
    # Vector Store
    VECTOR_STORE_DIR: str = config("VECTOR_STORE_DIR", default="vector_store")
    EMBEDDING_MODEL: str = config("EMBEDDING_MODEL", default="all-MiniLM-L6-v2")
    
    # Development
    DEBUG: bool = config("DEBUG", default=True, cast=bool)
    ENVIRONMENT: str = config("ENVIRONMENT", default="development")
    
    class Config:
        env_file = ".env"

settings = Settings()

