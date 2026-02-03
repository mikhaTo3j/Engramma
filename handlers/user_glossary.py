from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from services.user_glossary_service import (
    add_term_to_user,
    get_user_terms ,
    remove_term_from_user
)


router = Router()


@router.message(Command("add_to_my"))
async def add_to_my_cmd(message: Message):
    term_name = message.text.replace("/add_to_my", "").strip()
    if not term_name:
        await message.answer("Укажи термин: /add_to_my Нейрон")
        return

    ok = add_term_to_user(message.from_user.id, term_name)
    await message.answer(
        "✅ Добавлено в твой словарь" if ok else "❌ Термин не найден или уже добавлен"
    )


@router.message(Command("my_glossary"))
async def my_glossary_cmd(message: Message):
    terms = get_user_terms(message.from_user.id)
    if not terms:
        await message.answer("📭 Твой словарь пуст")
        return

    text = "📘 <b>Твой словарь</b>\n\n" + "\n\n".join(
        f"<b>{t.term}</b>\n{t.definition}" for t in terms
    )
    await message.answer(text)

@router.message(Command("remove_from_my_glossary"))
async def remove_from_my_glossary_cmd(message: Message):
    term_name = message.text.replace("/remove_from_my_glossary", "", 1).strip()

    if not term_name:
        await message.answer(
            "❌ Укажи термин\n"
            "Формат:\n"
            "<code>/remove_from_my_glossary Термин</code>"
        )
        return

    ok = remove_term_from_user(message.from_user.id, term_name)

    if ok:
        await message.answer(f"🗑 Термин <b>{term_name}</b> удалён из твоего словаря")
    else:
        await message.answer(
            "❌ Термин не найден в твоём словаре"
        )