from fastapi import FastAPI

from database import engine, Base
from router.laptop_router import router as laptop_router
from router.category_router import router as category_router 
from router.auth_router import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(laptop_router)
app.include_router(category_router)
app.include_router(auth_router)