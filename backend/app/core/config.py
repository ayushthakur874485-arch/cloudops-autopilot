
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "CloudOps Autopilot"
    APP_VERSION: str = "0.1.0"
    ENVIRONMENT: str = "development"

    AWS_PROFILE: str = "cloudops-platform"
    AWS_ROLE_ARN: str = ""
    AWS_EXTERNAL_ID: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
