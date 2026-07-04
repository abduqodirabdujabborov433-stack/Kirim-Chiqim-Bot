from aiogram.types import ReplyKeyboardMarkup, KeyboardButton ,InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

from db import get_expense_by_user, get_income_by_user

menu_button = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="+ Kirim qo'shish", callback_data="add_income"),
            InlineKeyboardButton(text="- Chiqim qo'shish", callback_data="add_expense")
        ],

        [
            InlineKeyboardButton(text="Kirim statistikasini ko'rish", callback_data="check_income_statistics"),
            InlineKeyboardButton(text="Chiqim statistikasini ko'rish", callback_data="check_expense_statistics")
        ],
        [
            InlineKeyboardButton(text="Balansni ko'rish", callback_data="check_balance")
        ],
        [InlineKeyboardButton(text="Tarixni tozalash", callback_data="clear_history")]
    ]
)


start_button = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Ro'yxatdan o'tish", callback_data="register")
        ]
        
    ]
)



def incomes_button(user_id):
    button = InlineKeyboardBuilder()
    incomes = get_income_by_user(user_id)

    for transaction_id, transaction_type, amount, description, owner_id, created_at in incomes:
        button.button(
            text=f"{description} | {amount} UZS | {created_at}",
            callback_data=f"income_{transaction_id}"
        )

    button.button(
        text="Tarixni tozalash", callback_data=f"clear_incomes_{user_id}"
    )

    button.adjust(1)
    return button.as_markup()


def expenses_button(user_id):
    button = InlineKeyboardBuilder()
    expenses = get_expense_by_user(user_id)

    for transaction_id, transaction_type, amount, description, owner_id, created_at in expenses:
        button.button(
            text=f"{description} | {amount} UZS | {created_at}",
            callback_data=f"expense_{transaction_id}"
        )

    button.button(
        text="Tarixni tozalash", callback_data=f"clear_expenses_{user_id}"
    )

    button.adjust(1)
    return button.as_markup()


accept_button = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Tasdiqlash", callback_data="accept")]
    ],one_time_keyboard=True,
    resize_keyboard=True
    
)

def confirm_income_keyboard(transaction_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="Ha, o'chirsin", callback_data=f"confirm_income_{transaction_id}"),
            InlineKeyboardButton(text="Yo'q, bekor qil", callback_data=f"cancel_income_{transaction_id}")
        ]
    ])


def confirm_expense_keyboard(transaction_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="Ha, o'chirsin", callback_data=f"confirm_expense_{transaction_id}"),
            InlineKeyboardButton(text="Yo'q, bekor qil", callback_data=f"cancel_expense_{transaction_id}")
        ]
    ])


