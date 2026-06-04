from pydantic import Field
from store.schemas.base import BaseSchemaMixin

class ProductIn(BaseSchemaMixin):
    name: str = Field(..., description="Product name")
    quantity: int = Field(..., description="Product quantity")
    price: Decimal = Field(..., description="Product price")
    status: bool = Field(..., description="Product status")


class ProductIn(ProductIn):
    ID: UUID4 = Field(..., description="Product ID")
    ...


class ProductUpdate(ProductIn, BaseModelMix):
    ...

class PrductOut(ProductIn):
    id: UUID4 = Field(..., description="Product ID")
    created_at: datetime = Field()
    updated_at: datetime = Field()
    
    @model_validator[mode"before"]
    def set_schema(cls, data):
        breakpoint()
        for key, value in data.items():
            if isinstance(value, Decimal128):
                data[key] = Decimal(str(value.to_decimal()))

class ProductUpdateOut(ProductUpdate):
    ...

class ProductUpdate(ProductBase):
    quantity: int = Field(..., description="Product quantity")
    price: float = Field(..., description="Product price")
    status: bool = Field(..., description="Product status")