import os
from aiogram import Bot,Dispatcher
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN=os.getenv("BOT_TOKEN")
ADMIN_ID=int(os.getenv("ADMIN_ID"))



bot=Bot(BOT_TOKEN)

dp=Dispatcher()





