from fastapi import APIRouter,HTTPException,Depends,Form,Request, Header, UploadFile, File
from starlette import status
from fastapi.responses import PlainTextResponse

from model import UserLog, UserOut
from database import get_db,Session,UserInfo
from get import PlayerDep, update_something
from utils import upload_to_minio, get_avatar_url
user_router = APIRouter()
from logger import logger
@user_router.put("/avatar/set", response_class=PlainTextResponse, summary="修改头像")
async def update_avatar(user: PlayerDep, session: Session = Depends(get_db), avatar: UploadFile = File(...)):
    """返回新的头像链接"""
    try:
        avatar_path = await upload_to_minio(user.user_id, avatar)
        if update_something(session, UserInfo, user.user_id, "avatar_path", avatar_path):
            return get_avatar_url(avatar_path)
    except Exception as e:
        logger.error(e)
        raise HTTPException(status_code=503, detail=str(e))