from fastapi import APIRouter, HTTPException, Depends
from model import UserSignal
from database import get_db, Session, UserInfo
from get import PlayerDep

secret_signal_dismiss = APIRouter()

@secret_signal_dismiss.delete("/dismiss-secret-signal/{user_id}", response_model=UserSignal)
async def dismiss_secret_signal(player:PlayerDep, db: Session = Depends(get_db)):


    myinfo = db.query(UserInfo).filter(UserInfo.user_id == player.user_id).first()
    userinfo = db.query(UserInfo).filter(UserInfo.user_id == myinfo.mate).first()
    if not userinfo:
        raise HTTPException(status_code=404, detail="Partner not found")
    if not userinfo.mate:
        raise HTTPException(status_code=401, detail="Not Partner case 1")
    if not myinfo.mate:
        raise HTTPException(status_code=401, detail="Not Partner case 2")
    userinfo.mate = None
    myinfo.mate = None
    db.commit()
    return myinfo