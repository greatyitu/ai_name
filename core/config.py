import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv
from datetime import timedelta

load_dotenv()

class Settings(BaseSettings):
    # 服务配置
    APP_NAME: str = os.getenv("APP_NAME")
    APP_HOST: str = os.getenv("APP_HOST")
    APP_PORT: int = int(os.getenv("APP_PORT"))

    # 数据库配置
    DB_URI: str = os.getenv("DB_URI")

    # 邮件配置
    MAIL_USERNAME: str = os.getenv("MAIL_USERNAME")
    MAIL_PASSWORD: str = os.getenv("MAIL_PASSWORD")
    MAIL_FROM: str = os.getenv("MAIL_FROM")
    MAIL_PORT: int = int(os.getenv("MAIL_PORT"))
    MAIL_SERVER: str = os.getenv("MAIL_SERVER")
    MAIL_FROM_NAME: str = os.getenv("MAIL_FROM_NAME")
    MAIL_STARTTLS: bool = bool(os.getenv("MAIL_STARTTLS"))
    MAIL_SSL_TLS: bool = bool(os.getenv("MAIL_SSL_TLS"))

    # JWT配置
    JWT_SECRET_KEY: str = os.getenv("JWT_SECRET_KEY")
    JWT_ACCESS_TOKEN_EXPIRES: timedelta = timedelta(days=int(os.getenv("JWT_ACCESS_TOKEN_EXPIRE_DAYS")))
    JWT_REFRESH_TOKEN_EXPIRES: timedelta = timedelta(days=int(os.getenv("JWT_REFRESH_TOKEN_EXPIRE_DAYS")))

    # api key
    DEEPSEEK_API_KEY: str = os.getenv("DEEPSEEK_API_KEY")

settings = Settings()