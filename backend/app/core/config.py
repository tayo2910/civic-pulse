from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "CivicPulse API"
    DEBUG: bool = True

    POSTGRES_USER: str = "civicpulse"
    POSTGRES_PASSWORD: str = "civicpulse"
    POSTGRES_DB: str = "civicpulse"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432

    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

    SECRET_KEY: str = "change-me-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    S3_BUCKET: str = "civicpulse-uploads"
    S3_REGION: str = "us-east-1"
    S3_ENDPOINT: str = ""

    CORS_ORIGINS: list[str] = ["http://localhost:3000"]

    class Config:
        env_file = ".env"


settings = Settings()
