from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

TERM_OF_THE_DAY = {
    "term": "Нейропластичность",
    "definition": (
        "Нейропластичность — это способность мозга изменять свою "
        "структуру и функции в ответ на опыт, обучение или повреждения."
    )
}


@router.message(Command("term_of_day"))
async def term_of_day(message: Message):
    await message.answer(
        "Термин дня \n\n"
        f"{TERM_OF_THE_DAY['term']}\n\n"
        f"{TERM_OF_THE_DAY['definition']}"
    )
