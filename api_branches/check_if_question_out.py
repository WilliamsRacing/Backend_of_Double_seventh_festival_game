from fastapi import APIRouter, HTTPException, Depends

from database import get_db, Session, UserInfo, Program, program_types
from sqlalchemy import and_
from get import PlayerDep
check_question_out = APIRouter()
@check_question_out.get('/check-out/{program_type}')
async def question_out_check(program_type: program_types, player: PlayerDep, db: Session = Depends(get_db)):
    myinfo = db.query(UserInfo).filter(UserInfo.user_id == player.user_id).one()
    mate_id = myinfo.mate
    program_info = db.query(Program).filter(and_(Program.creator_id == mate_id, Program.program_type == program_type)).all()
    lst = []
    for prg in program_info:
        dic = {}
        if prg.question_number != 0:
            dic["Available Program"] = prg.program_id
            dic["update_time"] = prg.updated_time
            lst.append(dic)
    if lst == []:
        raise HTTPException(status_code=404,detail="No Question Out")
    return lst

