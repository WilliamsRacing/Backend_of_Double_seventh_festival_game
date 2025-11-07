from fastapi import APIRouter, HTTPException, Depends
from database import get_db, Session, UserInfo, Record

poster_get = APIRouter()
@poster_get.get("/poster/{record_id}")
async def get_poster(record_id: str, db: Session = Depends(get_db)):
    record_info = db.query(Record).filter(record_id == Record.record_id).first()
    if not record_info:
        raise HTTPException(status_code=404,detail="Record not found")

    return record_info