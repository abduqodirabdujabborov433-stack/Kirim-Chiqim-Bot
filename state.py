from aiogram.fsm.state import StatesGroup, State

from aiogram.fsm.state import State, StatesGroup


class AddIncomeState(StatesGroup):
    amount=State()
    note=State()


class AddExpenseState(StatesGroup):
    amount=State()
    note=State()


class AddUser(StatesGroup):
    fullname = State()
    nickname = State()

