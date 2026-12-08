from pathlib import Path

# المسار الرئيسي للمشروع
BASE_DIR = Path(__file__).resolve().parent.parent

# مسارات المجلدات الأساسية
CONFIG_DIR = BASE_DIR / "config"
MODELS_DIR = BASE_DIR / "models"
DATA_DIR = BASE_DIR / "data"

# مسارات بيانات الطلاب والحضور
STUDENTS_DIR = DATA_DIR / "students"
ATTENDANCE_DIR = DATA_DIR / "attendance"
DATABASE_DIR = DATA_DIR / "database"

# مسار قاعدة البيانات
DB_PATH = DATABASE_DIR / "visionattend.db"

# إعدادات التعرف على الوجوه
FACE_MODEL_NAME = "buffalo_l"
DETECTION_SIZE = (640, 640)

# إعدادات تشغيل الذكاء الاصطناعي
EXECUTION_PROVIDERS = ["CPUExecutionProvider"]