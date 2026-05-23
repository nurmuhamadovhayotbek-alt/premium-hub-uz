import asyncio
import os
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder

# Бот автоматически берет токен из настроек Render
TOKEN = os.getenv("BOT_TOKEN", "8769835032:AAGG0dqjbrgZfv8Vi2K2hf2YBhGBKcxZLF0")
# Бот берет номера твоих карт из настроек Render
UZ_CARD = os.getenv("CARD_NUMBER", "5614682112032943")
VISA_CARD = os.getenv("VISA_CARD", "4023060246600372")
# Владелец карты
CARD_OWNER = "Nurmuhamadov.X"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Ответ на команду /start
@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    kb = [
        [
            types.KeyboardButton(text="💎 Купить Premium"),
            types.KeyboardButton(text="👤 Профиль"),
        ],
        [types.KeyboardButton(text="ℹ️ Поддержка")]
    ]
    keyboard = types.ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True, input_field_placeholder="Menyu")
    await message.answer(
        f"Привет, {message.from_user.first_name}! Добро пожаловать в Premium Hub UZ. Здесь можно купить Telegram Premium в сумах.",
        reply_markup=keyboard
    )

# Ответ на кнопку "Купить Premium"
@dp.message(F.text == "💎 Купить Premium")
async def buy_prem(message: types.Message):
    builder = InlineKeyboardBuilder()
    builder.add(types.InlineKeyboardButton(text="💎 Premium 1 мес. — 40 000 сум", callback_data="buy_uz_1"))
    builder.add(types.InlineKeyboardButton(text="💎 Premium 1 год — 400 000 сум", callback_data="buy_uz_12"))
    builder.adjust(1)
    await message.answer("Выберите срок подписки / Obuna muddatini tanlang:", reply_markup=builder.as_markup())

# Ответ на нажатие кнопки "Premium 1 мес."
@dp.callback_query(F.data == "buy_uz_1")
async def process_buy_1(callback: types.CallbackQuery):
    await callback.message.answer(
        f"🛍️ **Заказ: Telegram Premium 1 месяц**\n\n"
        f"💰 Стоимость: **40 000 сум**\n\n"
        f"💳 Для оплаты переведите ровно **40 000 сум** на одну из карт:\n"
        f"🇺🇿 **Uzcard/Humo:** `{UZ_CARD}`\n"
        f"💳 **Visa:** `{VISA_CARD}`\n"
        f"👤 Получатель: **{CARD_OWNER}**\n\n"
        f"👉 После перевода отправьте чек об оплате администратору в раздел **ℹ️ Поддержка**."
    )
    await callback.answer()

# Ответ на нажатие кнопки "Premium 1 год"
@dp.callback_query(F.data == "buy_uz_12")
async def process_buy_12(callback: types.CallbackQuery):
    await callback.message.answer(
        f"🛍️ **Заказ: Telegram Premium 1 год**\n\n"
        f"💰 Стоимость: **400 000 сум**\n\n"
        f"💳 Для оплаты переведите ровно **400 000 сум** на одну из карт:\n"
        f"🇺🇿 **Uzcard/Humo:** `{UZ_CARD}`\n"
        f"💳 **Visa:** `{VISA_CARD}`\n"
        f"👤 Получатель: **{CARD_OWNER}**\n\n"
        f"👉 После перевода отправьте чек об оплате администратору в раздел **ℹ️ Поддержка**."
    )
    await callback.answer()

# Ответ на кнопку "Профиль"
@dp.message(F.text == "👤 Профиль")
async def profile_cmd(message: types.Message):
    await message.answer(f"👤 Аккаунт:\n🆔 ID: {message.from_user.id}\n💰 Баланс: 0 сум")

# Ответ на кнопку "Поддержка"
@dp.message(F.text == "ℹ️ Поддержка")
async def support_cmd(message: types.Message):
    await message.answer("👨‍💻 Связь с администратором для отправки чеков: @nurmuham_medov_1")

async def main():
    print("Узбекский бот успешно запущен!")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
