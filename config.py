from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    
    OPEN_SANCTIONS_URL: str = "https://api.opensanctions.org"
    IP_API_URL: str = "http://ip-api.com/json"
    OPEN_SANCTIONS_API_KEY: str = ""
    FINGERPRINTJS_API_KEY: str = ""
    DATABASE_URL: str = "postgresql+asyncpg://user:password@localhost:5432/frauddb"
    EMAIL_VERIFICATION_API_KEY: str = ""
    PHONE_VERIFICATION_API_KEY: str = ""


settings = Settings()
