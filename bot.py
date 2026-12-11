import asyncio
import logging
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, LabeledPrice, PreCheckoutQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

# НАСТРОЙКИ
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_LINK = "https://t.me/+ТВОЯ_ССЫЛКА"  # <--- ВСТАВЬ ССЫЛКУ НА КАНАЛ
PRICE_STARS = 10

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

def main_menu():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"💎 Купить доступ ({PRICE_STARS} ⭐)", callback_data="buy")],
        [InlineKeyboardButton(text="👥 Партнерка", callback_data="ref")]
    ])
    return kb

@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("<b>Добро пожаловать!</b>\n\nЗдесь эксклюзивный контент 18+.\nЖми кнопку ниже.", reply_markup=main_menu())

@dp.callback_query(F.data == "ref")
async def ref_cmd(callback: CallbackQuery):
    ref_link = f"https://t.me/{(await bot.get_me()).username}?start=ref_{callback.from_user.id}"
    await callback.message.answer(f"👥 <b>Твоя ссылка:</b>\n<code>{ref_link}</code>\n\nЗа каждого друга ты получаешь 10%!")

@dp.callback_query(F.data == "buy")
async def buy_cmd(callback: CallbackQuery):
    prices = [LabeledPrice(label="Доступ", amount=PRICE_STARS)]
    await bot.send_invoice(
        chat_id=callback.from_user.id,
        title="Доступ в канал",
        description="Оплата Stars",
        payload="access",
        provider_token="",
        currency="XTR",
        prices=prices
    )
    await callback.answer()

@dp.pre_checkout_query()
async def pre_checkout(pre_checkout_q: PreCheckoutQuery):
    await bot.answer_pre_checkout_query(pre_checkout_q.id, ok=True)

@dp.message(F.successful_payment)
async def success(message: Message):
    await message.answer(f"✅ Оплата прошла!\n\n🔗 Ваша ссылка: {CHANNEL_LINK}")

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
