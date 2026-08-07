"""Harmless sample used by PromptQL connector smoke tests."""


def connector_status() -> str:
    """Return a stable value that is safe to inspect through the GitHub API."""
    return "ready-for-inspection"
