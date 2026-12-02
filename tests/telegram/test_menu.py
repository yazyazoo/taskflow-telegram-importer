from telethon.tl import functions, types

from taskflow_telegram_importer.telegram.menu import configure_taskflow_menu


class RecordingClient:
    def __init__(self) -> None:
        self.request = None

    async def __call__(self, request):
        self.request = request
        return True


async def test_configures_global_taskflow_web_app_menu() -> None:
    client = RecordingClient()

    await configure_taskflow_menu(client, "https://taskflow.example/ui/")

    request = client.request
    assert isinstance(request, functions.bots.SetBotMenuButtonRequest)
    assert isinstance(request.user_id, types.InputUserEmpty)
    assert isinstance(request.button, types.BotMenuButton)
    assert request.button.text == "Apri TaskFlow"
    assert request.button.url == "https://taskflow.example/ui/"
