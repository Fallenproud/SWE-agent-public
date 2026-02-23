from __future__ import annotations

import os


def get_config():
    """
    Returns the configuration for the frontend.
    """
    return {
        "APP_TITLE": os.environ.get("APP_TITLE", "SWE-agent"),
        "LOGO_URL": os.environ.get("LOGO_URL", "/static/logo.png"),  # Default to internal logo if not provided
        "GITHUB_URL": os.environ.get("GITHUB_URL", "https://github.com/princeton-nlp/swe-agent"),
        "DISCORD_URL": os.environ.get("DISCORD_URL", "https://discord.gg/AVEFbBn2rH"),
        "FOOTER_TEXT": os.environ.get("FOOTER_TEXT", "© 2024 SWE-agent Team"),
        "DEFAULT_MODEL": os.environ.get("DEFAULT_MODEL", "gpt4"),
        "SHOW_HEADER_LINKS": os.environ.get("SHOW_HEADER_LINKS", "true").lower() == "true",
    }
