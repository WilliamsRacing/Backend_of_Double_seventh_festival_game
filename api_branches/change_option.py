from http.client import HTTPException
from database import Option, Session, get_db
from fastapi import Depends, APIRouter, HTTPException


change_option = APIRouter()
@change_option.put('option/change')
async def option_add(option_id: str, option_text: str, db: Session = Depends(get_db)):
    option_info = db.get(Option, option_id)
    if option_info is None:
        raise HTTPException(status_code=404, detail='option not found')
    option_info.option_text = option_text
    db.commit()
    return option_info.option_id