from fastapi import APIRouter, HTTPException, Depends, Form
from model import UserSignal
from database import get_db, Session, UserInfo
from sqlalchemy import and_
from get import PlayerDep
secret_signal_check = APIRouter()

@secret_signal_check.post("/check-secret-signal")
async def check_secret_signal(player: PlayerDep, user_info: UserSignal = Form(), db: Session = Depends(get_db)):

    userinfo = db.query(UserInfo).filter(and_(UserInfo.secret_signal == user_info.secret_signal, UserInfo.user_id != player.user_id)).first()
    myinfo = db.query(UserInfo).filter(UserInfo.user_id == player.user_id).first()
    if not userinfo:
        raise HTTPException(status_code=404, detail="Partner not found")
    if userinfo.mate:
        raise HTTPException(status_code=401, detail="Partner already has mate")
    if myinfo.mate:
        raise HTTPException(status_code=401, detail="You already has mate")
    userinfo.mate = player.user_id
    myinfo.mate = userinfo.user_id
    db.commit()
    return {"mate_id": userinfo.mate}