from pydantic import BaseModel

class LaptopCreate(BaseModel):
    name:str
    price:int
    category_id: int


class LaptopUpdate(BaseModel):
    name:str
    price:int

class LaptopResponse(BaseModel):
    id:int
    name:str
    price:int
    
    class Config:
        from_attributes = True


class LaptopWithCategoryResponse(BaseModel):
    id: int
    name: str
    price: int
    category: str

    class Config:
        from_attributes = True