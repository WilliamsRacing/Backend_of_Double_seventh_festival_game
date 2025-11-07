from fastapi import APIRouter, Depends, Form
from model import EventCreate, EventBase
from database import get_db, Session, Program
from get import PlayerDep
program_create = APIRouter()
@program_create.post('/create-program', response_model=EventBase)
async def create_program(player: PlayerDep, program: EventCreate = Form(), db: Session = Depends(get_db)):
    addProgram = Program(correct_goal=program.correct_goal, creator_id=player.user_id, program_type=program.program_type, program_name=program.program_name)
    db.add(addProgram)
    db.commit()
    return addProgram
