import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from g4f.client import AsyncClient

TELEGRAM_TOKEN = '8731918307:AAFhOaR7z22T-nz8OMG1acJjXN5k5gDB7y0'

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()
client = AsyncClient()

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Привет! Я Alex с доступом к поиску в интернете. Спрашивай о чем угодно!")

@dp.message()
async def ai_handler(message: types.Message):
    await bot.send_chat_action(message.chat.id, "typing")

    try:
        # Добавляем параметр web_search=True
        response = await client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": message.text}],
            web_search=True  # Включает поиск в интернете
        )
        answer = response.choices[0].message.content
        await message.answer(answer)
    except Exception as e:
        await message.answer("Произошла ошибка при поиске информации.")
        print(f"Ошибка: {e}")

async def main():
    print("Бот с доступом в интернет запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
