from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from database import get_db

from Schema.laptop_Schema import(
    LaptopCreate,
    LaptopUpdate,
    LaptopResponse,
    LaptopWithCategoryResponse
    
)

from Services import laptop_Service

router = APIRouter(
    prefix="/laptops",
    tags=["Laptops"]
)

@router.get("/",response_model=list[LaptopResponse])
def get_laptops(db:Session=Depends(get_db)):
    return laptop_Service.get_all_laptops(db)

@router.post("/",response_model=LaptopResponse)
def creat_laptop(laptop:LaptopCreate,db:Session=Depends(get_db)):
    return laptop_Service.create_laptop(db,laptop)
@router.get("/with-category")
def get_laptops_with_category(
    db: Session = Depends(get_db)
):
    return laptop_Service.get_all_laptops_with_category(db)

@router.get("/{laptopid}",response_model=LaptopResponse)
def get_by_id(laptopid: int,db:Session=Depends(get_db)):
    laptop= laptop_Service.get_laptop_by_id(db,laptopid)
    if not laptop:
        raise HTTPException(
            status_code=404,
            detail="Laptop not found"
        )
 
    return laptop


# laptop_router.py

# @router.delete("/laptops/{id}")
# def delete_laptop(
#     id:int,
#     current_user=Depends(get_current_user)
# ):
#     if current_user.role != "Admin":
#         raise HTTPException(
#             status_code=403,
#             detail="Access Denied"
#         )