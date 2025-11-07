from fastapi import APIRouter, HTTPException, Depends

from database import get_db, Session, UserInfo, Program, program_types
from sqlalchemy import and_
get_example = APIRouter()
@get_example.get('/get-example/{program_type}')
async def get_example_func(program_type: program_types, db: Session = Depends(get_db)):
    program_info = db.query(Program).filter(and_(Program.description == 'EXAMPLE', Program.program_type == program_type)).all()
    lst = []
    for prg in program_info:
        dic = {}
        if prg.question_number != 0:
            dic["Available Program"] = prg.program_id
            dic['program_name'] = prg.program_name
            dic["update_time"] = prg.updated_time
            lst.append(dic)
    if lst == []:
        raise HTTPException(status_code=404,detail="No Example")
    return lst