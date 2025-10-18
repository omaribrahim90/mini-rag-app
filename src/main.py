from fastapi import FastAPI
from routes import base # give the main app access to the base route , so he can know about it
from routes import data # give the main app access to the data route , so he can know about it
 

app = FastAPI()

app.include_router(base.base_router)
app.include_router(data.data_router)