# e use the enums for the constant response values
#بدل مانكتبها كثوابت وذا بنغيرها نضطر اننا ندور على كل الكود  نصير نغيرها من هنا دايركت 
from enum import Enum

class ResponseSignal(Enum):
    FILE_TYPE_NOT_SUPPORTED = "file type is not supported"
    FILE_SIZE_EXCEEDS_LIMIT = "file size exceeds the maximum limit"
    FILE_UPLOADED_SUCCESSFULLY = "file uploaded successfully"
    FILE_UPLOADED_FAILED = "file upload failed"
    FILE_VALIDATION_PASSED = "file validation passed"