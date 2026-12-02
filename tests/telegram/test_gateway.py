from pathlib import Path
import logging

from telethon.tl import functions

from taskflow_telegram_importer.telegram.client import TelethonGateway


class FakeClient:
    def __init__(self) -> None:
        self.events: list[str] = []
        self.requests = []

    def add_event_handler(self, *_args) -> None:
        self.events.append("handler")

    async def start(self, *, bot_token: str) -> None:
        self.events.append(f"start:{bot_token}")

    async def __call__(self, request) -> bool:
        self.events.append("menu")
        self.requests.append(request)
        return True

    async def disconnect(self) -> None:
        self.events.append("disconnect")


class FailingMenuClient(FakeClient):
    async def __call__(self, _request) -> bool:
        raise RuntimeError("telegram unavailable")


class FakeHandlers:
    async def handle_callback(self, _event) -> None:
        return None

    async def handle_message(self, _event) -> None:
        return None


async def test_gateway_registers_menu_after_bot_login(tmp_path: Path) -> None:
    client = FakeClient()
    gateway = TelethonGateway(
        client,
        FakeHandlers(),
        bot_token="bot-token",
        session_path=tmp_path / "bot.session",
        taskflow_webui_url="https://taskflow.example/ui/",
    )

    await gateway.start()

    assert client.events[-2:] == ["start:bot-token", "menu"]
    assert isinstance(client.requests[0], functions.bots.SetBotMenuButtonRequest)


async def test_gateway_keeps_running_when_menu_registration_fails(
    tmp_path: Path, caplog,
) -> None:
    client = FailingMenuClient()
    gateway = TelethonGateway(
        client,
        FakeHandlers(),
        bot_token="bot-token",
        session_path=tmp_path / "bot.session",
        taskflow_webui_url="https://taskflow.example/ui/",
    )

    with caplog.at_level(logging.WARNING):
        await gateway.start()

    assert "start:bot-token" in client.events
    assert "could not register TaskFlow menu button" in caplog.text
