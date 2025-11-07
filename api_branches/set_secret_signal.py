from fastapi import APIRouter, HTTPException, Depends, Form
from model import UserBase, UserOut, UserSignal
from database import get_db, Session, UserInfo
from get import PlayerDep

secret_signal_set = APIRouter()

@secret_signal_set.post('/set_secret_signal')
async def set_secret_signal(player: PlayerDep, user_info: UserSignal = Form(), db: Session = Depends(get_db)):
    userinfo = db.query(UserInfo).filter(UserInfo.user_id == player.user_id).first()
    if not userinfo:
        raise HTTPException(status_code=404, detail= "User not found.")
    userinfo.secret_signal = user_info.secret_signal
    db.commit()
    return userinfo.secret_signal