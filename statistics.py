from aiogram import Router,F
from aiogram.types import CallbackQuery
from buttons import incomes_button,expenses_button

s_router = Router()


@s_router.callback_query(F.data == "check_income_statistics")
async def check_income_statistics(callback: CallbackQuery):
    await callback.message.answer("Marhamat Kirimlar tarixi", reply_markup=incomes_button(callback.from_user.id))

@s_router.callback_query(F.data == "check_expense_statistics")
async def check_expense_statistics(callback: CallbackQuery):
    await callback.message.answer("Marhamat Chiqimlar tarixi", reply_markup=expenses_button(callback.from_user.id))



