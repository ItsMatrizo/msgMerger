import os
import asyncio

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties


TOKEN = os.getenv("BOT_TOKEN")


bot = Bot(
    token=TOKEN,
    default=DefaultBotProperties(
        parse_mode=ParseMode.HTML
    )
)

dp = Dispatcher()


# پیام‌های هر کاربر جدا ذخیره می‌شود
users_messages = {}


@dp.message(Command("start"))
async def start(message: types.Message):
    users_messages[message.from_user.id] = []

    await message.answer(
        "شروع شد ✅\n"
        "پیام‌ها رو بفرست.\n"
        "برای دریافت خروجی /done بزن."
    )


@dp.message(Command("cancel"))
async def cancel(message: types.Message):
    users_messages.pop(message.from_user.id, None)

    await message.answer(
        "لغو شد ✅"
    )


@dp.message(Command("done"))
async def done(message: types.Message):

    user_id = message.from_user.id

    if user_id not in users_messages or not users_messages[user_id]:
        await message.answer(
            "هیچ پیامی ذخیره نشده."
        )
        return


    result = "\n".join(
        users_messages[user_id]
    )


    # پاک کردن بعد از خروجی
    users_messages[user_id] = []


    # تقسیم اگر طول زیاد شد
    limit = 4000

    for i in range(0, len(result), limit):
        await message.answer(
            result[i:i+limit]
        )



@dp.message()
async def save(message: types.Message):

    user_id = message.from_user.id


    # فقط بعد از /start ذخیره کند
    if user_id not in users_messages:
        return


    if message.text:
        users_messages[user_id].append(
            message.text
        )



async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())