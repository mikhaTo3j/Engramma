import aiogram
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram import Router, F
from services.glossary_service import (
    get_all_terms,
    add_term,
    get_random_term,
    get_term_by_id
)

from services.user_glossary_service import add_term_to_user

router = Router()

@router.message(Command("glossary"))
async def glossary_cmd(message: Message):
    terms = get_all_terms()
    if not terms:
        await message.answer("📚 Банк терминов пока пуст")
        return

    text = "📖 <b>Банк терминов</b>\n\n" + "\n\n".join(
        f"<b>{t.term}</b>\n{t.definition}" for t in terms
    )
    await message.answer(text)


@router.message(Command("add"))
async def add_cmd_space(message: Message):
    args = message.text.replace("/add", "", 1).strip()
    await _handle_add(message, args)


@router.message(aiogram.F.text.startswith("/add;"))
async def add_cmd_semicolon(message: Message):
    args = message.text.replace("/add;", "", 1).strip()
    await _handle_add(message, args)


async def _handle_add(message: Message, args: str):
    if ";" not in args:
        await message.answer("❌ Формат: <code>/add Термин;Определение</code>")
        return

    term, definition = map(str.strip, args.split(";", 1))
    if not term or not definition:
        await message.answer("❌ Термин и определение не могут быть пустыми")
        return

    ok = add_term(term, definition)
    await message.answer("✅ Термин добавлен" if ok else "⚠️ Такой термин уже существует")


@router.message(Command("term_of_the_day"))
async def term_of_the_day_cmd(message: Message):
    term = get_random_term()
    if not term:
        await message.answer("📭 Глоссарий пуст. Добавь термины через /add")
        return

    text = (
        "📘 <b>Term of the Day</b>\n\n"
        f"🔹 <b>{term.term}</b>\n"
        f"{term.definition}"
    )
    await message.answer(text, reply_markup=term_of_day_kb(term.id))


def term_of_day_kb(term_id: int):
    kb = InlineKeyboardBuilder()
    kb.button(text="➕ Добавить в мой словарь", callback_data=f"tod:add:{term_id}")
    kb.button(text="🔄 Другой термин", callback_data=f"tod:next:{term_id}")
    kb.adjust(1)
    return kb.as_markup()

@router.callback_query(aiogram.F.data.startswith("tod:add:"))
async def tod_add(callback: CallbackQuery):
    term_id = int(callback.data.split(":")[-1])
    term = get_term_by_id(term_id)

    if not term:
        await callback.answer("Термин не найден", show_alert=True)
        return

    ok = add_term_to_user(callback.from_user.id, term.term)
    await callback.answer("✅ Добавлено" if ok else "⚠️ Уже есть в твоём словаре")

@router.callback_query(aiogram.F.data.startswith("tod:next:"))
async def tod_next(callback: CallbackQuery):
    current_id = int(callback.data.split(":")[-1])
    term = get_random_term(exclude_id=current_id)

    if not term:
        await callback.answer("Других терминов нет", show_alert=True)
        return

    text = (
        "📘 <b>Term of the Day</b>\n\n"
        f"🔹 <b>{term.term}</b>\n"
        f"{term.definition}"
    )

    # обновляем то же сообщение, чтобы не спамить чат
    await callback.message.edit_text(text, reply_markup=term_of_day_kb(term.id))
    await callback.answer()