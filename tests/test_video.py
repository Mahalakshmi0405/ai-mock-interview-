from app.config import get_settings
from app.services.avatar_service import AvatarService


def test_video_requires_secure_beyond_presence_embed_url() -> None:
    settings = get_settings()
    original = settings.beyond_presence_embed_url
    try:
        settings.beyond_presence_embed_url = "https://bey.chat/example-agent"
        assert AvatarService().status()["available"] is True

        settings.beyond_presence_embed_url = "http://bey.chat/example-agent"
        assert AvatarService().status()["available"] is False

        settings.beyond_presence_embed_url = "https://attacker.example/video"
        assert AvatarService().status()["available"] is False
    finally:
        settings.beyond_presence_embed_url = original
