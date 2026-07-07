from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from database import get_db

from Schema.category_Schema import(
    Categorycreate,
    CategoryResponse
)

from Services import Category_Service

router = APIRouter(
    prefix="/category",
    tags=["Categorys"]
)

@router.get("/",response_model=list[CategoryResponse])
def get_all(db:Session=Depends(get_db)):
    return Category_Service.get_all_category(db)


@router.post("/",response_model=CategoryResponse)
def create_cate(cate:Categorycreate,db:Session=Depends(get_db)):
    return Category_Service.CreateCategory(db,cate)