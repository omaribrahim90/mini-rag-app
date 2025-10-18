from .BaseController import BaseController
 #. this means the file 
from fastapi import UploadFile
from models import ResponseSignal

class DataController(BaseController): # data coontroller will inherit from base controller 
    def __init__(self):
      super().__init__()
                            # to call the constructor of the parent class

    def validate_uploaded_file(self, file: UploadFile):

        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False , ResponseSignal.FILE_TYPE_NOT_SUPPORTED.value
            
        if file.size > self.app_settings.FILE_MAX_SIZE * 1024 * 1024: # convert to bytes
            return False , ResponseSignal.FILE_SIZE_EXCEEDS_LIMIT.value
            
        return True , ResponseSignal.FILE_VALIDATION_PASSED.value