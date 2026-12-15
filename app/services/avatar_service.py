from urllib.parse import urlparse

from app.config import get_settings


class AvatarService:
    def __init__(self) -> None:
        self.settings = get_settings()

    def status(self) -> dict:
        embed_url = self.settings.beyond_presence_embed_url.strip()
        parsed = urlparse(embed_url) if embed_url else None
        valid_url = bool(
            parsed
            and parsed.scheme == "https"
            and parsed.hostname == "bey.chat"
            and parsed.path.strip("/")
            and not parsed.username
            and not parsed.password
        )
        return {
            "available": valid_url,
            "provider": "Beyond Presence",
            "embed_url": embed_url if valid_url else None,
            "message": (
                "Managed Agent is configured."
                if valid_url
                else "Configure the Managed Agent iframe URL from Beyond Presence Studio."
            ),
        }
