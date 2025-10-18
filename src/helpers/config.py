from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str
    FILE_ALLOWED_TYPES: list 
    FILE_MAX_SIZE: int  # in MB

    model_config = SettingsConfigDict(env_file=".env")     #القيم لهذه الخصائص تُقرأ من ملف .env تلقائيًا بسبب model_config = SettingsConfigDict(env_file=".env").     



def get_settings() :            
    return Settings()
    #إنشاء object جديد من كلاس Settings
    #تعبئته بالقيم من .env
    #إرجاع هذا object لاستخدامه في أي مكان بالكود