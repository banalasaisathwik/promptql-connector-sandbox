"""Harmless fixture used by PromptQL live connector smoke tests."""


def connector_fixture_state() -> str:
    return "ready-candidate"
