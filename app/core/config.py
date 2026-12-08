from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    NVIDIA_API_KEY: str = ""
    NVIDIA_MODEL: str = "nvidia/nemotron-3-ultra-550b-a55b"

    NVIDIA_BOLT_API_KEY: str = ""
    NVIDIA_BOLT_MODEL: str = "nvidia/nemotron-3.5-bolt-e4b"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
