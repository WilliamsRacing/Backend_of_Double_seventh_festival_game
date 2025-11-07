from fastapi import APIRouter,HTTPException,Depends,Form,Request, Header
from starlette import status

from model import UserLog, UserOut
from database import get_db,Session,UserInfo
from get import PlayerDep
from sqlalchemy.exc import IntegrityError
import uuid
import random
import datetime

set_name = APIRouter()
@set_name.patch('/set-name', response_model=UserOut)
async def set_username(username: str, player: PlayerDep, db: Session = Depends(get_db)):
    user_info = db.query(UserInfo).filter(UserInfo.user_id == player.user_id).first()
    if user_info is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    user_info.username = username
    db.commit()
    return user_info
