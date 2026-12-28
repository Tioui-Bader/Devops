from pydantic_settings import SettingsConfigDict, BaseSettings


class Config(BaseSettings):
    JWT_SECRET: str
    JWT_ALGORITHM: str
    JWT_EXPIRATION: int

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


setting = Config() # pyright: ignore[reportCallIssue]