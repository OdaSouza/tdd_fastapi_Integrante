from pydantic import BaseModel
import uuid
from datetime import datetime


class BaseSchemaMixin(BaseModel):
    class Config:
        from_attributes = True
