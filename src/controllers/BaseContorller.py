# اشياء يتشارك فيها جميع الكنترولر اسويها بمكان واحد واستديعها بس 
# like the config settings , so i just have to load it one time here 
from helpers.config import get_settings
class BaseController:
    
    def __init__(self):
        self.app_settings = get_settings()  #هنا get_settings() ينشئ object من كلاس Settings، ويقرأ القيم من .env.
                                            #هذا object يحتوي كل الخصائص مثل: