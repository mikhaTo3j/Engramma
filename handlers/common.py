from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("start"))
async def start_cmd(message: Message):
    await message.answer(
        "Привет, я бот образовательного пректа энграмма!\n"
        "Повторяй изученное, закрепляй свои Энграммы.\n"
        "Используй /help, чтобы узнать команды."
    )


@router.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer(
        "/start — запуск\n"
        "/help — помощь\n"
        "/glossary — банк терминов\n"
        '/channel -- наш канал\n'
        '/support -- поддержка'
    )
@router.message(Command("channel"))
async def start_cmd(message: Message):
    await message.answer(
        "Изучай с нашим каналом https://t.me/engramz "
    )

@router.message(Command("support"))
async def start_cmd(message: Message):
    await message.answer(
        "Если возникли проблемы, обращайтесь. @mikha_To3j "
    )