# any app needs to have response to the default route
from fastapi import FastAPI , APIRouter ,Depends
import os
from helpers.config import get_settings

base_router = APIRouter(
    prefix="/api/v1",  # any riute this prefix will be before it => omar/3mk(/)   
    tags=["omar"] 
)

@base_router.get("/")   # يفضل ان الفنكشن هذي تستدعي اللوجيك فقط وماتقوم فيها داخل هذا الفايل  , aka endpoint
async def welcome(app_settings = Depends(get_settings)): 

   # app_settings = get_settings()

    app_name = app_settings.APP_NAME
    app_version = app_settings.APP_VERSION         
    return {
        "app_name": app_name ,
        "app_version": app_version ,
    }