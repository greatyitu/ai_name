from core.mail import create_mail_instance
from fastapi_mail import FastMail
from sqlalchemy.ext.asyncio import AsyncSession
from models import AsyncSessionFactory

async def get_session() -> AsyncSession:
    async with AsyncSessionFactory() as session:
        yield session


async def get_mail() -> FastMail:
    return create_mail_instance()
