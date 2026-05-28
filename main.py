import os 
import asyncio

from note_parser import parse_task
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from speech_service import transcribe_audio
from pathlib import Path
from llm_service import structure_note_with_llm

load_dotenv()

token = os.getenv('TELEGRAM_BOT_TOKEN')

if not token:
    raise RuntimeError("Не найден TELEGRAM_BOT_TOKEN. Проверь файл .env")

bot = Bot(token=token)
dp = Dispatcher()
VOICE_DIR = Path("voices")
VOICE_DIR.mkdir(exist_ok=True)

async def process_task_text(message: Message, text: str, source: str):
    await message.answer("Структурирую задачу через локальную LLM...")

    structured_note = await asyncio.to_thread(
        structure_note_with_llm,
        text
    )

    await message.answer(
        f"{source}\n\n"
        f"{structured_note}"
    )

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Добро пожаловать, я бот для управления задачами! Вы можете прислать мне команду /help, чтобы узнать, что я умею или просто написать или надиктовать свою задачу, и я помогу вам её организовать.")

@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "Я умею принимать текстовые задачи и выделять из них дату и время.\n\n"
        "Пример:\n"
        "Записаться к врачу завтра в 10:00\n\n"
        "Голосовые сообщения тоже распознаю"
    )

@dp.message(F.text)
async def handle_text(message: Message):
    await process_task_text(
        message=message,
        text=message.text,
        source="Я получил текстовую задачу:"
    )

@dp.message(F.voice)
async def handle_voice(message: Message):
    await message.answer("Голосовое получено. Распознаю...")

    voice = message.voice

    if voice is None:
        await message.answer("Не удалось получить голосовое сообщение.")
        return

    file = await bot.get_file(voice.file_id)

    if file.file_path is None:
        await message.answer("Не удалось получить путь к голосовому файлу.")
        return

    voice_path = VOICE_DIR / f"{voice.file_id}.ogg"
    await bot.download_file(file.file_path, destination=voice_path)  # скачиваем

    recognized_text = await asyncio.to_thread(
        transcribe_audio,
        str(voice_path)
    )

    if not recognized_text:
        await message.answer(
            "Не удалось распознать текст из голосового сообщения. "
            "Попробуй сказать фразу чуть чётче."
        )
        return

    
    await process_task_text(
    message=message,
    text=recognized_text,
    source=f"Я распознал голосовое сообщение:\n\nПолучилась задача:"
)
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

