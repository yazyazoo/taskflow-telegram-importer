from __future__ import annotations

from telethon.tl import functions, types


async def configure_taskflow_menu(client, webui_url: str) -> None:
    await client(
        functions.bots.SetBotMenuButtonRequest(
            user_id=types.InputUserEmpty(),
            button=types.BotMenuButton("Apri TaskFlow", webui_url),
        )
    )
