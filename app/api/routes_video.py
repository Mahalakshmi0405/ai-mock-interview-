from fastapi import APIRouter

from app.services.avatar_service import AvatarService

router = APIRouter(prefix="/api/video", tags=["video"])


@router.get("/status")
def video_status():
    return AvatarService().status()
