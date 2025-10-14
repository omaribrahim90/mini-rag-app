# any app needs to have response to the default route
from fastapi import FastAPI , APIRouter
import os

base_router = APIRouter(
    prefix="/omar/3mk",  # any riute this prefix will be before it => omar/3mk(/)   
    tags=["omar"] 
)

@base_router.get("/")
async def welcome() : 
    app_name = os.getenv("APP_NAME")
    app_version = os.getenv("APP_VERSION") 
    return {
        "app_name": app_name ,
        "app_version": app_version ,
    }