from fastapi import FastAPI
from fastapi_mail import FastMail, MessageSchema, MessageType
from fastapi import Depends
from dependencies import get_mail
from aiosmtplib import SMTPResponseException
from routers.auth_router import router as auth_router
from routers.name_router import router as name_router
from core.config import settings
import uvicorn

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="AI姓名生成服务",
)

app.include_router(name_router)
app.include_router(auth_router)

if __name__ == '__main__':
    uvicorn.run("main:app", host=settings.APP_HOST, port=settings.APP_PORT, reload=True)
