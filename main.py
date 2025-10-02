from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
import asyncio
from instagram_file import instagram_downloader
from you_tube import yt_downloader

API_TOKEN = "7230000025:AAGBuKj0Pi9sHtHx2o7nM8T2ku6asMq_xSU"
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def menu_handler(message: types.Message):
    await message.answer("salom")


@dp.message(F.text.startswith("https://"))
async def menu_handler(message: types.Message):
    text = instagram_downloader(link=message.text)
    datas = text['result']
    for data in datas:
        if data['type'] == "image/jpeg":
            result = data['url']
            await message.answer_photo(photo=result)
        if data['type'] == "video/mp4":
            result = data['url']
            # data = text['result'][0]['url']
            await message.answer_video(video=result)


@dp.message(F.text.startswith("https://"))
async def menu_handler(message: types.Message):
    text = yt_downloader(link=message.text)
    datacha = text['result']
    for dat in datacha:

        if dat['type'] == "video/mp4":
            result = dat['url']
            # data = text['result'][0]['url']
            await message.answer_video(video=result)


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())



async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
