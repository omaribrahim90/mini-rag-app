from .BaseController import BaseController #. this means the file 
from fastapi import UploadFile

class DataController(BaseController): # data coontroller will inherit from base controller 
    __init__(self):
        super().__init__()  # to call the constructor of the parent class

    def validate_file(self, file: UplodeFile):

        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            retrun False 
        if file.size > self.app_settings.FILE_MAX_SIZE * 1024 * 1024: # convert to bytes
            return 
            
        return True