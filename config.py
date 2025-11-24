import os

from dotenv import load_dotenv

# Завантажує змінні з .env
load_dotenv()

class Config:
    # Секретний ключ для Flask-WTF та сесій
    SECRET_KEY = os.environ.get('SECRET_KEY', 'fallback_secret')

    # Підключення до бази даних PostgreSQL
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')

    # Вимкнути зайві попередження SQLAlchemy
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Режим розробки
    DEBUG = os.environ.get('DEBUG', 'False') == 'True'

    # Приклад для завантаження файлів
    UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}