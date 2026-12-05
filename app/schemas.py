from pydantic import BaseModel, Field
from datetime import datetime

class JobCreate(BaseModel):
    text: str = Field(min_length=1, max_length=5000)

class JobOut(BaseModel):
    id: int
    text: str
    status: str
    result: str | None
    error: str | None
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}
