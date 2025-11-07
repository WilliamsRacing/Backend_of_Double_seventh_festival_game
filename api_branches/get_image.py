from fastapi import APIRouter,HTTPException,Depends,Form,Request, Header, UploadFile, File
from starlette import status
from fastapi.responses import PlainTextResponse

from model import UserLog, UserOut
from database import get_db, Session, Question
from get import PlayerDep, update_something
from utils import upload_to_minio, get_question_img_url
question_image = APIRouter()
from logger import logger
@question_image.get("/get/image", response_class=PlainTextResponse, summary="获取头像")
async def get_img(question_id: str, session: Session = Depends(get_db)):
    """返回新的头像链接"""
    try:
        QInfo = session.get(Question, question_id)
        return get_question_img_url(QInfo.img_url)
    except Exception as e:
        logger.error(e)
        raise HTTPException(status_code=503, detail=str(e))