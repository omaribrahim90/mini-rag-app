from FastAPI import FastAPI ,APIRouter ,Depends ,UploadFile
import os 
from helpers.config import get_settings
from controllers import DataController


data_router = APIRouter(
    prefix = "api/v1/data" ,
    tags = ["data , files "]
)

@data_router.get("/Uplode/{prject_id}") # كل مارفعت ملف لازم يكون له رقم 
async def uplode_file(prject_id : str , file : UplodeFile ,
app_settings = Depends(get_settings)) :  # we will do the validation like : size , file type  , so first we have to identify the req we need in the env

#now in the controller we will do the logic 
           
           is_valid = DataController().validate_file(file) # we will create this method in the data controller

           return is_valid



