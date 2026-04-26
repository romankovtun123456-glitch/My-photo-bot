import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import replicate

# Отримуємо токени зі змінних оточення (Render їх підставить сам)
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
REPLICATE_API_TOKEN = os.getenv("REPLICATE_API_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привіт! Надішли фото, і я зроблю його студійним.")

@dp.message(lambda message: message.photo)
async def handle_photo(message: types.Message):
    await message.answer("Обробляю фото... Зачекайте.")
    photo = message.photo[-1]
    file = await bot.get_file(photo.file_id)
    photo_url = f"https://api.telegram.org/file/bot{TOKEN}/{file.file_path}"
    
    # Виклик моделі на Replicate
    output = replicate.run(
        "stability-ai/stable-diffusion-img2img:15a3689ee13b0d2616e98820eca31d4c3abcd36672fc6affc2bf874136691456",
        input={"image": photo_url, "prompt": "Professional studio portrait, high quality", "prompt_strength": 0.6}
    )
    await message.answer_photo(output[0], caption="Готово!")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
