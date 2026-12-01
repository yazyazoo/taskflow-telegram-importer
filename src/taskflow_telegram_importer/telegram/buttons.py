from __future__ import annotations

from telethon.tl import types


def webview_button(text: str, url: str) -> types.KeyboardInlineButton:
    """Create an inline button that opens its URL in Telegram's WebView."""
    return types.KeyboardInlineButton(text, types.InlineButtonTypeWebView(url))
