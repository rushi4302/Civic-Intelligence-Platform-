from datetime import datetime

from pydantic import BaseModel, ConfigDict


class PostCreate(BaseModel):
    title: str
    description: str
    location: str
    image_url: str | None = None

class PostUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    location: str | None = None
    image_url: str | None = None

class PostResponse(BaseModel):
    id: int
    user_id: int
    title: str
    description: str
    category: str
    location: str
    image_url: str | None
    status: str
    priority: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)