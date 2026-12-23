from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str

    model_config = SettingsConfigDict(
        env_file=".env",  # 自动从项目根目录读取
        env_file_encoding="utf-8",
        extra="ignore",
    )

setting = Settings()