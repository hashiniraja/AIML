"""
Configuration File
Face Recognition Attendance System
Created: April 13, 2026
Last Updated: April 13, 2026
"""

from datetime import datetime

# Project Information
PROJECT_NAME = "Face Recognition Attendance System"
PROJECT_VERSION = "1.0.0"
PROJECT_AUTHOR = "Raja"
PROJECT_CREATE_DATE = "2026-04-13"
PROJECT_UPDATE_DATE = "2026-04-13"

# System Configuration
CAMERA_INDEX = 0
CONFIDENCE_THRESHOLD = 0.6
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
FPS = 30

# Database Configuration
DB_NAME = "attendance.db"
DB_PATH = "./database/"

# Face Detection Configuration
DETECTION_SCALE_FACTOR = 1.3
MIN_NEIGHBORS = 5
FACE_SIZE_MIN = 30

# Attendance Settings
ATTENDANCE_TABLE = "attendance"
USERS_TABLE = "users"
LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"
LOG_FILE = "system.log"

# Date/Time Formats
DATE_FORMAT = "%Y-%m-%d"
TIME_FORMAT = "%H:%M:%S"
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

# System Dates
SYSTEM_START_DATE = datetime.strptime("2026-04-13", DATE_FORMAT)
CURRENT_SESSION_DATE = datetime.now()

# Email Configuration (Optional)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_FROM = "noreply@facerecognition.com"

# Flask Web Configuration
FLASK_HOST = "0.0.0.0"
FLASK_PORT = 5000
FLASK_DEBUG = False

# Logging Configuration
LOG_LEVEL = "INFO"
MAX_LOG_SIZE = 10485760  # 10MB

# Code Version History
VERSION_HISTORY = {
    "1.0.0": {
        "date": "2026-04-13",
        "description": "Initial Release",
        "features": [
            "Real-time face detection",
            "Attendance logging with timestamps",
            "SQLite database storage",
            "Camera feed integration"
        ]
    }
}

def get_config():
    """Return current configuration as dictionary"""
    return {
        'project_name': PROJECT_NAME,
        'version': PROJECT_VERSION,
        'author': PROJECT_AUTHOR,
        'created': PROJECT_CREATE_DATE,
        'updated': PROJECT_UPDATE_DATE,
        'flask_host': FLASK_HOST,
        'flask_port': FLASK_PORT,
    }

if __name__ == "__main__":
    config = get_config()
    print("System Configuration")
    print("=" * 50)
    for key, value in config.items():
        print(f"{key}: {value}")
