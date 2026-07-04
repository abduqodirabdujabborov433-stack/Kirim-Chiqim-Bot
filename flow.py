from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from state import AddIncomeState, AddExpenseState
from db import add_amount, get_user_balance, subtract_amount, update_user_balance

f_router = Router()

@f_router.callback_query(F.data == "add_income")
async def add_income(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("Iltimos kirim summasini kiriting:")
    await state.set_state(AddIncomeState.amount)

@f_router.message(AddIncomeState.amount)
async def process_income_amount(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Iltimos faqat raqam kiriting:")
        return
    amount = int(message.text)
    await state.update_data(amount=amount)
    await message.answer("Iltimos kirim tavsifini kiriting:")
    await state.set_state(AddIncomeState.note)

@f_router.message(AddIncomeState.note)
async def process_income_note(message: Message, state: FSMContext):
    note = message.text
    await state.update_data(note=note)
    data = await state.get_data()
    amount = int(data.get("amount"))
    note = data.get("note")
    user_id = message.from_user.id
    add_amount(user_id, amount, note)
    current_balance = get_user_balance(user_id)
    new_balance = current_balance + amount
    update_user_balance(new_balance, user_id)
    await message.answer(f"Kirim muvaffaqiyatli qo'shildi!\nKirim summasi: {amount} so'm\nTavsif: {note}\nSizning balansingiz: {new_balance} so'm")
    await state.clear()

@f_router.callback_query(F.data == "add_expense")
async def add_expense(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("Iltimos chiqim summasini kiriting:")
    await state.set_state(AddExpenseState.amount)

@f_router.message(AddExpenseState.amount)
async def process_expense_amount(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Iltimos faqat raqam kiriting:")
        return
    amount = int(message.text)
    await state.update_data(amount=amount)
    await message.answer("Iltimos chiqim tavsifini kiriting:")
    await state.set_state(AddExpenseState.note)

@f_router.message(AddExpenseState.note)
async def process_expense_note(message: Message, state: FSMContext):
    note = message.text
    await state.update_data(note=note)
    data = await state.get_data()
    amount = int(data.get("amount"))
    note = data.get("note")
    user_id = message.from_user.id
    subtract_amount(user_id, amount, note)
    current_balance = get_user_balance(user_id)
    new_balance = current_balance - amount
    update_user_balance(new_balance, user_id)
    await message.answer(f"Chiqim muvaffaqiyatli qo'shildi!\nChiqim summasi: {amount} so'm\nTavsif: {note}\nSizning balansingiz: {new_balance} so'm")
    await state.clear()