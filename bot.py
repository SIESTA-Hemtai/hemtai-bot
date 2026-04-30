import asyncio
import os
from datetime import datetime, timedelta
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, BotCommand
from aiogram.filters import Command

# Конфигурация
TOKEN = "8687925828:AAGmj5xeEhdzv3e1tWHomH8jrohO92ZsRYs"
CHANNEL_ID = -1003769719894
SUPPORT_USERNAME = "@dedpomoshnik"

bot = Bot(token=TOKEN)
dp = Dispatcher()


TARIFFS = {
    "10 дней": {"days": 10, "price": 50},
    "15 дней": {"days": 15, "price": 150},
    "31 день": {"days": 31, "price": 250},
    "60 дней": {"days": 60, "price": 500},
}


async def set_commands():
    commands = [
        BotCommand(command="start", description="🔄 Главное меню"),
        BotCommand(command="support", description="🆘 Поддержка"),
    ]
    await bot.set_my_commands(commands)

# Главное меню
def get_main_keyboard():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📦 Посмотреть тарифы", callback_data="show_tariffs")],
        [InlineKeyboardButton(text="🆘 Поддержка", url=f"tg://resolve?domain={SUPPORT_USERNAME[1:]}")],
    ])
    return kb

# Клавиатура тарифов
def get_tariffs_keyboard():
    buttons = []
    for name, data in TARIFFS.items():
        buttons.append([
            InlineKeyboardButton(
                text=f"{name} — {data['price']}₽",
                callback_data=f"buy_{data['days']}"
            )
        ])
    buttons.append([InlineKeyboardButton(text="🔙 Назад", callback_data="back_to_main")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

# Команда /start
@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "🎌 <b>HEMTAI — Закрытый VIP канал</b>\n\n"
        "▸ Эксклюзивная авторская манга\n"
        "▸ Ранний доступ к главам\n"
        "▸ Уникальный контент без цензуры\n\n"
        "🔒 <b>Выберите действие:</b>",
        parse_mode="HTML",
        reply_markup=get_main_keyboard()
    )

# Команда поддержки
@dp.message(Command("support"))
async def support(message: Message):
    await message.answer(
        f"📞 <b>Служба поддержки</b>\n\n"
        f"По всем вопросам обращайтесь:\n"
        f"👤 {SUPPORT_USERNAME}\n\n"
        f"🕐 Время ответа: до 24 часов\n\n"
        f"Для возврата в меню нажмите /start",
        parse_mode="HTML"
    )

# Показ тарифов
@dp.callback_query(lambda c: c.data == "show_tariffs")
async def show_tariffs(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "📋 <b>Доступные тарифы VIP:</b>\n\n"
        "┌ <b>10 дней</b> — 50₽\n"
        "├ <b>15 дней</b> — 150₽\n"
        "├ <b>31 день</b> — 250₽\n"
        "└ <b>60 дней</b> — 500₽\n\n"
        "💰 <i>После оплаты доступ открывается автоматически</i>\n"
        "🔗 <i>Ссылка на канал — одноразовая</i>",
        parse_mode="HTML",
        reply_markup=get_tariffs_keyboard()
    )
    await callback.answer()

# Возврат в главное меню
@dp.callback_query(lambda c: c.data == "back_to_main")
async def back_to_main(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "🎌 <b>HEMTAI — Закрытый VIP канал</b>\n\n"
        "▸ Эксклюзивная авторская манга\n"
        "▸ Ранний доступ к главам\n"
        "▸ Уникальный контент без цензуры\n\n"
        "🔒 <b>Выберите действие:</b>",
        parse_mode="HTML",
        reply_markup=get_main_keyboard()
    )
    await callback.answer()

# Покупка тарифа
@dp.callback_query(lambda c: c.data.startswith("buy_"))
async def buy_tariff(callback: types.CallbackQuery):
    days = int(callback.data.split("_")[1])
    tariff_name = f"{days} дней"
    price = TARIFFS[tariff_name]["price"]
    
    await callback.message.edit_text(
        f"💳 <b>Оформление заказа</b>\n\n"
        f"📦 Тариф: <b>{tariff_name}</b>\n"
        f"💰 Стоимость: <b>{price}₽</b>\n\n"
        f"🔐 После оплаты вы получите:\n"
        f"▸ Одноразовую ссылку на канал\n"
        f"▸ Доступ на {days} дней\n"
        f"▸ Автоматическое продление по желанию\n\n"
        f"⚠️ <i>Платёжная система: ЮKassa</i>\n\n"
        f"Для оплаты нажмите кнопку ниже 👇",
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text=f"💎 Оплатить {price}₽", callback_data=f"payment_{days}")],
            [InlineKeyboardButton(text="🔙 К тарифам", callback_data="show_tariffs")],
        ])
    )
    await callback.answer()

# Заглушка для оплаты (потом заменим на ЮKassa)
@dp.callback_query(lambda c: c.data.startswith("payment_"))
async def payment_stub(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "🔄 <b>Платёжная система настраивается</b>\n\n"
        "Сейчас оплата временно недоступна.\n"
        "Пожалуйста, обратитесь в поддержку:\n"
        f"👤 {SUPPORT_USERNAME}\n\n"
        "Приносим извинения за неудобства!",
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🆘 Написать в поддержку", url=f"tg://resolve?domain={SUPPORT_USERNAME[1:]}")],
            [InlineKeyboardButton(text="🔙 В меню", callback_data="back_to_main")],
        ])
    )
    await callback.answer()

async def main():
    await set_commands()
    print("✅ Бот запущен и готов к работе!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())