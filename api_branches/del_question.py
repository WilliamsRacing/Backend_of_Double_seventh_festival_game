from fastapi import APIRouter,HTTPException,Depends
from model import QuizQuestion
from database import get_db, Session, program_types, Program, program_types, Question
from sqlalchemy import and_
from utils import minio_delete
from setting import setting
question_delete = APIRouter()

@question_delete.delete('/delete-question/{question_id}')
async def delete_question(question_id, db: Session = Depends(get_db)):
    question_info = db.query(Question).filter(Question.question_id == question_id).first()
    program_info = db.query(Program).filter(Program.program_id == question_info.program_id).first()
    if not question_info:
        raise HTTPException(status_code=404, detail='Question not found')
    if question_info.img_url:
        await minio_delete(bucket_name=setting.MINIO_BUCKET_NAME, object_name=question_info.img_url)
    db.delete(question_info)
    program_info.question_number -= 1
    db.commit()
    return {'message': 'Question deleted successfully'}