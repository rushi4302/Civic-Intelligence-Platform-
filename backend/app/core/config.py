from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "Civic Intelligence Platform API"
    api_v1_prefix: str = "/api/v1"


settings = Settings()
