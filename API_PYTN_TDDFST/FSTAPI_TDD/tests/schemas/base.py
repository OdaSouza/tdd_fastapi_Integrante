from pydantic import UUID4, Field, BaseModel
import uuid

class BaseSchemaMixin (BaseModel):
    ID: UUID4 = Field(default_factory=uuid.uuid4, alias="_id")
    created_at datetime = field(default_factory=datetime.utcnow)
    updated_at datetime = field(default_factory=datetime.utcnow)