from pathlib import Path


MOBILE_CSS = Path(__file__).parents[1] / "webui-mobile" / "mobile.css"


def test_mobile_workflow_containers_cannot_exceed_viewport() -> None:
    css = MOBILE_CSS.read_text(encoding="utf-8")

    assert ".task-run" in css
    assert "details" in css
    assert "max-width: 100%" in css
    assert "overflow-wrap: anywhere" in css


def test_mobile_json_wraps_without_horizontal_scroll() -> None:
    css = MOBILE_CSS.read_text(encoding="utf-8")

    assert "pre" in css
    assert "overflow-x: hidden" in css
    assert "white-space: pre-wrap" in css
