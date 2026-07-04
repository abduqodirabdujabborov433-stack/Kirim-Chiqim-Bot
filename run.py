import asyncio
import logging
from config import bot , dp
from db import create_table
from commands import c_router
from flow import f_router
from clear_history import delete_t_router
from statistics import s_router

dp.include_router(c_router)
dp.include_router(f_router)
dp.include_router(s_router)
dp.include_router(delete_t_router)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    create_table()
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())