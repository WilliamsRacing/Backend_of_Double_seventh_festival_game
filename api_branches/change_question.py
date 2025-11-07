from fastapi import APIRouter, HTTPException, Depends, Form
from model import QuizQuestionChange
from database import get_db, Session, Program, program_types, Question
from setting import setting
from utils import QuestionDeps, minio_delete
import json
question_change = APIRouter()

@question_change.put('/change-question',description='''

*question_id is required

request body (question)\n

format:(must be str)

{\n
  "question_text": "string",\n
  "correct_option": "string",\n
}\n

''')
async def create_question(QDep: QuestionDeps, quiz_question: str = Form(...), db: Session = Depends(get_db)):
    try:
        question_data = json.loads(quiz_question)
        question = QuizQuestionChange(**question_data)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid question JSON')
    except Exception as e:
        raise HTTPException(status_code=400, detail=f'Error parsing question: {str(e)}')
    img_path = QDep.split("||")[-3]
    program_id = QDep.split("||")[-2]
    question_id = QDep.split("||")[-1]
    print(question_id)
    oldQuestion = db.query(Question).filter(Question.question_id == question_id).first()

    if not oldQuestion:
        raise HTTPException(status_code=404, detail='Question not found')
    try:
        if oldQuestion.img_url:
            pass
    except AttributeError:
        pass
    program_info = db.query(Program).filter(Program.program_id == program_id).first()
    db.delete(oldQuestion)
    db.commit()
    if program_info.program_type == program_types.COMPREHENSION_TEST or program_info.program_type == program_types.YOU_KNOW_ME_BEST:
        question_info = Question(question_id=question_id, program_id=program_id,
                                 question_text=question.question_text,
                                 correct_option=question.correct_option)
        db.add(question_info)
        db.commit()
        return {"question_id": question_info.question_id}
    elif program_info.program_type == program_types.YOU_DRAW_I_GUESS:
        question_info = Question(question_id=question_id, program_id=program_id,
                                 img_url=img_path,
                                 question_text=question.question_text,
                                 correct_option=question.correct_option)
        db.add(question_info)
        db.commit()
        return {"question_id": question_info.question_id}


'''
import
'''

'''
PUT
question_change = APIRouter()

    question_id
    program_id = Column(CHAR(36),ForeignKey("Program.program_uuid",ondelete="CASCADE"),nullable=False)
    img_url = Column(CHAR(255),nullable=True)
    question_text : Mapped[str]=mapped_column(Text,nullable=False)
    option_a: Mapped[str]=mapped_column(String(255))
    option_b: Mapped[str]=mapped_column(String(255))
    option_c: Mapped[str]=mapped_column(String(255))
    option_d: Mapped[str]=mapped_column(String(255))
    correct_option: Mapped[str]=mapped_column(String(1),nullable=False)
'''

