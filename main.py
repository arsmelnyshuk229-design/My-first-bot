import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import InlineKeyboardBuilder


API_TOKEN = 'os.getenv("BOT_TOKEN")' 
ADMIN_ID = 8446209197

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Кроки анкети
class Order(StatesGroup):
    waiting_for_name = State()
    waiting_for_phone = State()

# Старт бота
@dp.message(Command("start"))
async def start(message: types.Message):
    # Робимо красиві кнопки під повідомленням
    builder = InlineKeyboardBuilder()
    builder.row(types.InlineKeyboardButton(text="📅 Записатись на послугу", callback_data="book"))
    
    await message.answer(
        f"Привіт, {message.from_user.first_name}! Я бот для запису. Натисніть кнопку нижче:",
        reply_markup=builder.as_markup()
    )

# Реакція на кнопку
@dp.callback_query(F.data == "book")
async def start_booking(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.answer("Як вас звати?")
    await state.set_state(Order.waiting_for_name)
    await callback.answer()

# Отримуємо ім'я
@dp.message(Order.waiting_for_name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(user_name=message.text)
    await message.answer("Тепер напишіть ваш номер телефону(наприклад : 0961234567):")
    await state.set_state(Order.waiting_for_phone)

# Отримуємо телефон і фініш
@dp.message(Order.waiting_for_phone)
async def get_phone(message: types.Message, state: FSMContext):
    data = await state.get_data()
    name = data['user_name']
    phone = message.text
    
    # Звіт тобі (адміну)
    report = f"🚀 Нова заявка!\n👤 Ім'я: {name}\n📞 Тел: {phone}"
    await bot.send_message(ADMIN_ID, report)
    
    await message.answer("Дякуємо! Ми вам зателефонуємо.")
    await state.clear()

# Запуск
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())	