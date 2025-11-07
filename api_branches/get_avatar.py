from fastapi import APIRouter,HTTPException,Depends,Form,Request, Header, UploadFile, File
from starlette import status
from fastapi.responses import PlainTextResponse

from model import UserLog, UserOut
from database import get_db,Session,UserInfo
from get import PlayerDep, update_something
from utils import upload_to_minio, get_avatar_url
user_avatar = APIRouter()
from logger import logger
@user_avatar.get("/avatar", response_class=PlainTextResponse, summary="获取头像")
async def get_avatar(user: PlayerDep, session: Session = Depends(get_db)):
    """返回新的头像链接"""
    try:
        userInfo = session.get(UserInfo, user.user_id)
        if not userInfo:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
        return get_avatar_url(userInfo.avatar_path)
    except Exception as e:
        logger.error(e)
        raise HTTPException(status_code=503, detail=str(e))