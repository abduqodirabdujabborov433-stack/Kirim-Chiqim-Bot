from aiogram import Router, F
from aiogram.types import CallbackQuery
from buttons import confirm_income_keyboard, confirm_expense_keyboard
from db import clear_incomes, clear_expenses, delete_transaction, get_transaction

delete_t_router = Router()

@delete_t_router.callback_query(F.data.startswith("clear_incomes_"))
async def clear_incomes_callback(callback: CallbackQuery):
    user_id = int(callback.data.split("_", 2)[2])
    if user_id == callback.from_user.id:
        clear_incomes(user_id)
        await callback.message.answer("Sizning kirimlaringiz tozalandi.")
    else:
        await callback.message.answer("Bu amalni faqat o'zingiz bajarishingiz mumkin.")

@delete_t_router.callback_query(F.data.startswith("clear_expenses_"))
async def clear_expenses_callback(callback: CallbackQuery):
    user_id = int(callback.data.split("_", 2)[2])
    if user_id == callback.from_user.id:
        clear_expenses(user_id)
        await callback.message.answer("Sizning chiqimlaringiz tozalandi.")
    else:
        await callback.message.answer("Bu amalni faqat o'zingiz bajarishingiz mumkin.")

@delete_t_router.callback_query(F.data.startswith("income_"))
async def delete_income_callback(callback: CallbackQuery):
    transaction_id = int(callback.data.split("_", 1)[1])
    transaction = get_transaction(transaction_id)

    if not transaction:
        await callback.message.answer("Bu kirim topilmadi.")
        return

    if transaction[4] != callback.from_user.id:
        await callback.message.answer("Bu amalni faqat o'zingiz bajarishingiz mumkin.")
        return

    await callback.message.edit_text(
        f"Siz haqiqatan ham {transaction[2]} so'm kirim yozuvini o'chirmoqchimisiz?",
        reply_markup=confirm_income_keyboard(transaction_id)
    )
    await callback.answer()

@delete_t_router.callback_query(F.data.startswith("expense_"))
async def delete_expense_callback(callback: CallbackQuery):
    transaction_id = int(callback.data.split("_", 1)[1])
    transaction = get_transaction(transaction_id)

    if not transaction:
        await callback.message.answer("Bu chiqim topilmadi.")
        return

    if transaction[4] != callback.from_user.id:
        await callback.message.answer("Bu amalni faqat o'zingiz bajarishingiz mumkin.")
        return

    await callback.message.edit_text(
        f"Siz haqiqatan ham {transaction[2]} so'm chiqim yozuvini o'chirmoqchimisiz?",
        reply_markup=confirm_expense_keyboard(transaction_id)
    )
    await callback.answer()

@delete_t_router.callback_query(F.data.startswith("confirm_income_"))
async def confirm_delete_income_callback(callback: CallbackQuery):
    transaction_id = int(callback.data.split("_", 2)[2])
    transaction = get_transaction(transaction_id)

    if not transaction:
        await callback.message.answer("Bu kirim topilmadi.")
        return

    if transaction[4] != callback.from_user.id:
        await callback.message.answer("Bu amalni faqat o'zingiz bajarishingiz mumkin.")
        return

    amount = transaction[2]
    delete_transaction(transaction_id)
    await callback.message.answer(f"Kirim {amount} so'm o'chirildi.")

@delete_t_router.callback_query(F.data.startswith("cancel_income_"))
async def cancel_delete_income_callback(callback: CallbackQuery):
    await callback.message.answer("Kirim o'chirish bekor qilindi.")

@delete_t_router.callback_query(F.data.startswith("confirm_expense_"))
async def confirm_delete_expense_callback(callback: CallbackQuery):
    transaction_id = int(callback.data.split("_", 2)[2])
    transaction = get_transaction(transaction_id)

    if not transaction:
        await callback.message.answer("Bu chiqim topilmadi.")
        return

    if transaction[4] != callback.from_user.id:
        await callback.message.answer("Bu amalni faqat o'zingiz bajarishingiz mumkin.")
        return

    amount = transaction[2]
    delete_transaction(transaction_id)
    await callback.message.answer(f"Chiqim {amount} so'm o'chirildi.")

@delete_t_router.callback_query(F.data.startswith("cancel_expense_"))
async def cancel_delete_expense_callback(callback: CallbackQuery):
    await callback.message.answer("Chiqim o'chirish bekor qilindi.")
