from telethon.tl import types

from taskflow_telegram_importer.telegram.buttons import webview_button


def test_webview_button_opens_configured_url_inside_telegram() -> None:
    button = webview_button(
        "Apri WebUI TaskFlow",
        "https://taskflow.redprimrose.mov/ui/telegram-ui/",
    )

    assert isinstance(button, types.KeyboardInlineButton)
    assert isinstance(button.type, types.InlineButtonTypeWebView)
    assert button.text == "Apri WebUI TaskFlow"
    assert button.type.url == "https://taskflow.redprimrose.mov/ui/telegram-ui/"
