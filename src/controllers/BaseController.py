
from helpers.config import get_settings, Settings
import os
import random
import string

class BaseController:
    
    def __init__(self):

        self.app_settings = get_settings()
        self.base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__))) # go back 3 levels to reach src/
        self.file_dir = os.path.join(
            self.base_dir,
         "assets/files", 
         )
        
      