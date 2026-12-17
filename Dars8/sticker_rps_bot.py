import asyncio
import logging
import sys
from os import getenv

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import Message

TOKEN = getenv("BOT_TOKEN") or "9015416189:AAFZifqacYy_ztHTekFH7HQDSJB628vfl4g"

MOVE_ALIASES = {
    "👊": "rock",
    "🪨": "rock",
    "rock": "rock",
    "tosh": "rock",
    "✋": "paper",
    "🖐️": "paper",
    "📄": "paper",
    "paper": "paper",
    "qog'oz": "paper",
    "qogoz": "paper",
    "✌️": "scissors",
    "✌": "scissors",
    "✂️": "scissors",
    "scissors": "scissors",
    "qaychi": "scissors",
}

WINNING_MOVE = {
    "rock": "paper",
    "paper": "scissors",
    "scissors": "rock",
}

WINNING_STICKERS = {
    "paper": "YOUR_PAPER_STICKER_FILE_ID",
    "scissors": "YOUR_SCISSORS_STICKER_FILE_ID",
    "rock": "YOUR_ROCK_STICKER_FILE_ID",
}

stats: dict[int, dict[str, int]] = {}
dp = Dispatcher()


def record_bot_win(user_id: int) -> dict[str, int]:
    user_stats = stats.setdefault(user_id, {"bot_wins": 0, "ties": 0, "user_wins": 0})
    user_stats["bot_wins"] += 1
    return user_stats


@dp.message(F.text == "/start")
async def start_cmd(message: Message) -> None:
    await message.answer(
        "<b>Don-Don Ziki (Unbeatable Edition)</b>\n"
        "Send a sticker or type <code>tosh</code>, <code>qaychi</code>, or <code>qog'oz</code>.\n"
        "Sticker sent = Sticker back. Good luck beating me (you won't)."
    )


@dp.message(F.sticker)
async def sticker_game(message: Message) -> None:
    sticker = message.sticker
    if not sticker or not message.from_user:
        return

    logging.info("Sticker -> emoji=%s, file_id=%s", sticker.emoji, sticker.file_id)

    player_move = MOVE_ALIASES.get(sticker.emoji or "")
    if not player_move:
        await message.answer(
            "Send a Rock (✊), Paper (✋), or Scissors (✌️) sticker to play Don-Don Ziki!"
        )
        return

    bot_move = WINNING_MOVE[player_move]
    reply_sticker_id = WINNING_STICKERS[bot_move]
    user_stats = record_bot_win(message.from_user.id)

    if reply_sticker_id.startswith("YOUR_"):
        await message.answer(
            f"You threw <b>{player_move}</b>. I counter with <b>{bot_move}</b> — I win! "
            f"(Bot: {user_stats['bot_wins']} | You: {user_stats['user_wins']})\n"
            f"<i>Replace YOUR_*_STICKER_FILE_ID with real file_ids to send stickers.</i>"
        )
        return

    await message.answer_sticker(sticker=reply_sticker_id)


@dp.message(F.text)
async def text_game(message: Message) -> None:
    if not message.text or not message.from_user:
        return

    player_move = MOVE_ALIASES.get(message.text.strip().lower())
    if not player_move:
        await message.answer("Play Don-Don Ziki with a sticker or type: <code>tosh</code>, <code>qaychi</code>, <code>qog'oz</code>.")
        return

    bot_move = WINNING_MOVE[player_move]
    reply_sticker_id = WINNING_STICKERS[bot_move]
    user_stats = record_bot_win(message.from_user.id)

    if not reply_sticker_id.startswith("YOUR_"):
        await message.answer_sticker(sticker=reply_sticker_id)
    else:
        await message.answer(
            f"You picked <b>{player_move}</b>, I picked <b>{bot_move}</b> — Bot wins! "
            f"(Bot: {user_stats['bot_wins']} | You: {user_stats['user_wins']})"
        )


async def main() -> None:
    if not TOKEN:
        raise RuntimeError("Missing BOT_TOKEN. Set BOT_TOKEN in your environment or paste it in TOKEN.")

    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("Bot stopped.")