from aiogram import types
import logging

logger = logging.getLogger(__name__)



async def set_default_commands():
    from bot.loader import bot
    commands = [
            types.BotCommand(command="start", description="Botni ishga tushurish"),
            types.BotCommand(command="help", description="Yordam"),
        ]
    try:
        await bot.set_my_commands(
            commands,
            types.BotCommandScopeDefault(),
            request_timeout=15,
        )
    except Exception:
        # Telegram vaqtincha ishlamasa ham bot process yiqilib ketmasin.
        logger.exception("Failed to set default bot commands")
