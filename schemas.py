from pydantic import BaseModel, field_validator

class ProductCreate(BaseModel):
    name     : str
    category : str
    price    : float
    stock    : int

    @field_validator('price')
    def price_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('price must be positive')
        return v

    @field_validator('stock')
    def stock_must_be_positive(cls, v):
        if v < 0:
            raise ValueError('stock cannot be negative')
        return v

    @field_validator('name')
    def name_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError('name cannot be empty')
        return v.lower()

class ProductResponse(BaseModel):
    id       : int
    name     : str
    category : str
    price    : float
    stock    : int

    class Config:
        from_attributes = True