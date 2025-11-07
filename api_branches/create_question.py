from fastapi import APIRouter, HTTPException, Depends, Form
from model import QuizQuestion, QuestionRequest
from database import get_db, Session, program_types, Program, program_types, Question
from sqlalchemy import and_
from utils import QuestionDeps
import json
question_create = APIRouter()

@question_create.post('/create', description='''

    :param QuestionInfo:
    :param quiz_question:
    :param db:
    
    
    {
        "question_text": "string",
        "correct_option": "string"
    }
    '''

                      )
async def create_question(QuestionInfo: QuestionDeps, quiz_question: str = Form(...), db: Session = Depends(get_db)):

    try:
        question_data = json.loads(quiz_question)
        question = QuizQuestion(**question_data)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid question JSON')
    except Exception as e:
        raise HTTPException(status_code=400, detail=f'Error parsing question: {str(e)}')

    program_id = QuestionInfo.split('||')[-2]
    question_id = QuestionInfo.split('||')[-1]
    img_path = QuestionInfo.split('||')[-3]
    program_info = db.query(Program).filter(program_id == Program.program_id).first()
    if not program_info:
        raise HTTPException(status_code=404, detail='Program not found')
    if program_info.program_type == program_types.COMPREHENSION_TEST or program_info.program_type == program_types.YOU_KNOW_ME_BEST:
        question_info = Question(question_id=question_id, program_id=program_id, img_url=img_path, question_text=question.question_text, correct_option=question.correct_option)
        db.add(question_info)
        program_info.question_number += 1
        db.commit()
        return {"question_id":question_info.question_id}
    elif program_info.program_type == program_types.YOU_DRAW_I_GUESS:
        question_info = Question(question_id=question_id,
                                 program_id=program_id,
                                 img_url=img_path,
                                 question_text=question.question_text,
                                 correct_option=question.correct_option)
        db.add(question_info)
        program_info.question_number += 1
        db.commit()
        return {"question_id": question_info.question_id}


''' 

import
'''

'''
POST
question_create = APIRouter()

    program_id = Column(CHAR(36),ForeignKey("Program.program_uuid",ondelete="CASCADE"),nullable=False)
    img_url = Column(CHAR(255),nullable=True)
    question_text : Mapped[str]=mapped_column(Text,nullable=False)
    option_a: Mapped[str]=mapped_column(String(255))
    option_b: Mapped[str]=mapped_column(String(255))
    option_c: Mapped[str]=mapped_column(String(255))
    option_d: Mapped[str]=mapped_column(String(255))
    correct_option: Mapped[str]=mapped_column(String(1),nullable=False)
'''