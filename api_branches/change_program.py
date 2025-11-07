from fastapi import APIRouter, Depends, HTTPException
from model import EventCreate, EventBase
from database import get_db, Session, Program
from sqlalchemy import and_
from sqlalchemy.orm import Session
from get import PlayerDep
update_program = APIRouter()
@update_program.put("/programs/{program_id}")
def update_user(
        program_id: str,
        update_data: EventCreate,
        player: PlayerDep,
        db: Session = Depends(get_db)
):
    # 1. 获取目标对象（不加载关联数据）
    program = db.query(Program).filter(and_(program_id == Program.program_id, player.user_id == Program.creator_id)).first()
    if not program:
        raise HTTPException(status_code=404, detail="Not Found")
    if program.description == 'EXAMPLE':
        raise HTTPException(status_code=401, detail="No Authorization")
    if program.program_type == update_data.program_type:
        # 2. 仅更新非关联字段
        for key, value in update_data.dict(exclude_unset=True).items():
            # 只更新用户表自身字段
            if hasattr(program, key) and not key.endswith("_id"):
                setattr(program, key, value)

        # 3. 提交时只处理当前对象（级联操作不会触发）
        db.commit()
        return program
    else:
        addProgram = Program(program_id=program_id, creator_id=player.user_id, program_type=update_data.program_type, program_name=update_data.program_name, question_number=0, correct_goal=update_data.correct_goal)

        db.add(addProgram)
        db.delete(program)
        db.commit()
        return addProgram