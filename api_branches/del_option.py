from database import Option, Session, get_db
from fastapi import Depends, APIRouter


delete_option = APIRouter()
@delete_option.delete('option/delete')
async def option_delete(option_id: str, db: Session = Depends(get_db)):
    option = db.get(Option, option_id)
    db.delete(option)
    db.commit()
    return {"message": "Option deleted"}