from aiogram import Router,F
from aiogram.types import Message,CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from db import add_user, check_user, check_nickname, get_user_balance, clear_history as clear_history_db
from buttons import menu_button, start_button, accept_button
from state import AddUser




c_router=Router()
@c_router.message(Command("start"))
async def start(message: Message):
    await message.answer("Assalomu alaykum! Botga xush kelibsiz. Ro'yxatdan o'tish uchun quyidagi tugmani bosing.", reply_markup=start_button)

@c_router.message(Command("menu"))
async def menu(message: Message):
    user_id = message.from_user.id
    if not check_user(user_id):
        await message.answer("Siz hali ro'yxatdan o'tmagansiz. Iltimos ro'yxatdan o'ting.", reply_markup=start_button)
        return
    await message.answer("Asosiy menyu:", reply_markup=menu_button)

@c_router.callback_query(F.data == "register")
async def register(callback: CallbackQuery, state: FSMContext):
    checked_user = check_user(callback.from_user.id)
    if checked_user:
        await callback.message.answer("Siz allaqachon ro'yxatdan o'tgansiz.", reply_markup=menu_button)
        return
    await callback.message.answer("Assalomu alaykum! Ro'yxatdan o'tish uchun ismingizni kiriting:")
    await state.set_state(AddUser.fullname)


@c_router.message(AddUser.fullname)
async def process_fullname(message: Message, state: FSMContext):
    await state.update_data(fullname=message.text)
    await message.answer("Iltimos nickname kiriting:")
    await state.set_state(AddUser.nickname)

@c_router.message(AddUser.nickname)
async def process_nickname(message: Message, state: FSMContext):
    nickname = message.text
    if check_nickname(nickname):
        await message.answer("Bu nickname allaqachon mavjud. Iltimos boshqa nickname kiriting:")
        return
    await state.update_data(nickname=message.text)

    data = await state.get_data()
    fullname = data.get("fullname")
    nickname = message.text
    username = message.from_user.username
    user_id = message.from_user.id
    add_user(fullname, nickname, user_id,  username)
    await message.answer(f"Ro'yxatdan o'tdingiz!\nIsm: {fullname}\nNickname: {nickname}\nTelegram Username: {username}", reply_markup=menu_button)
    await state.clear()

@c_router.callback_query(F.data == "check_balance")
async def check_balance(callback: CallbackQuery):
    user_id = callback.from_user.id
    balance = get_user_balance(user_id)
    await callback.message.answer(f"Sizning balansingiz: {balance} so'm")


@c_router.callback_query(F.data=="clear_history")
async def clear_history_handler(callback: CallbackQuery):
    await callback.message.answer("""Sizning barcha tarixingiz tozalanishi xohlaysizmi?\n\n\nKerak bo'lsa quyidagi tugmani bosing.""", reply_markup=accept_button)

@c_router.callback_query(F.data=="accept")
async def accept_clear_history(callback: CallbackQuery):
    user_id = callback.from_user.id
    clear_history_db(user_id)
    await callback.message.answer("Sizning barcha tarixingiz tozalandi.")