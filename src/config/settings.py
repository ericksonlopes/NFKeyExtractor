from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    ENV: str

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    POSTGRES_DATABASE: str

    @property
    def database_url(self) -> str:
        return (f"postgresql+psycopg2://"
                f"{self.POSTGRES_USER}:"
                f"{self.POSTGRES_PASSWORD}@"
                f"{self.POSTGRES_HOST}/"
                f"{self.POSTGRES_DATABASE}"
                )

    class Config:
        env_file = ".env"


settings = Settings()
