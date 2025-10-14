from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv(".env")  # take environment variables from .env

from routes import base # give the main app access to the base route , so he can know about it


app = FastAPI()

app.include_router(base.base_router)
