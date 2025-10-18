from fastapi import FastAPI
from routes import base # give the main app access to the base route , so he can know about it
 

app = FastAPI()

app.include_router(base.base_router)
