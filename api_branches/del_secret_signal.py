from fastapi import APIRouter,HTTPException,Depends
from database import get_db,Session,UserInfo
from get import PlayerDep
secret_signal_del = APIRouter()

@secret_signal_del.delete("/delete-secret-signal")
async def delete_secret_signal(player:PlayerDep, db: Session = Depends(get_db)):
    userinfo = db.query(UserInfo).filter(UserInfo.user_id == player.user_id).first()
    if not userinfo:
        raise HTTPException(status_code=404, detail="User not found")
    userinfo.secret_signal = None
    return userinfo
