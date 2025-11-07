from database import Option, Session, get_db
from fastapi import Depends, FastAPI, Request, Response, APIRouter, Form, HTTPException
from model import OptionBase

add_option = APIRouter()
@add_option.post('option/add/{question_id}')
async def option_add(question_id: str, option_text: str = Form(...), option_order: str = Form(...), db: Session = Depends(get_db)):
    try:
        option_add = Option(question_id=question_id, option_text=option_text, option_order=option_order)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    db.add(option_add)
    db.commit()
    return option_add.option_id
