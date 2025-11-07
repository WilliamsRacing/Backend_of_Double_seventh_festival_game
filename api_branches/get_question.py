from fastapi import APIRouter,HTTPException,Depends
from fastapi.responses import PlainTextResponse
from model import QuizQuestion
from database import get_db, Session, program_types, Program, program_types, Question
from sqlalchemy import and_
from utils import get_question_img_url
question_get = APIRouter()

# @question_get.get('/get-question/{program_id}')
# async def get_question(program_id: str, db: Session = Depends(get_db)):
#     results = db.query(Question).filter(Question.program_id == program_id).all()
#     outputList = []
#     for result in results:
#         output = {
#             "question_id": result.question_id,
#             "question_text": result.question_text,
#             "img_url": get_question_img_url(result.img_url),
#         }
#         outputList.append(output)
#     return outputList

@question_get.get('/get-question/{question_id}')
async def get_question(question_id: str, db: Session = Depends(get_db)):
    result = db.query(Question).filter(Question.question_id == question_id).first()
    # outputList = []
    #
    # output = {
    #         "question_id": result.question_id,
    #         "question_text": result.question_text,
    #         "img_url": get_question_img_url(result.img_url),
    # }
    if not result:
        raise HTTPException(status_code=404, detail='Question not found')
    return result