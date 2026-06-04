from pydantic import BaseModel
import uuid
from datetime import datetime


class CreateBaseModel(BaseModel):
    id: UUID4 = Field(default_factory=datetime.utcnow)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    @model_serializer
    def set_model(self) -> dict:
        breakpoint()
        self_dict = dict(self)
        
        for key, value in self_dict.items():
            if insistance(value, Decimal):
                self_dict[key] = Decimal128(str[value])
        return self_dict