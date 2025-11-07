import uuid
from fastapi import APIRouter, HTTPException, Depends, Request
from database import Session, Question, Program, get_db, Record, program_types
from typing import Dict
from fastapi.responses import JSONResponse
from sqlalchemy import and_
from get import PlayerDep, check_multiple_choice
post_answer = APIRouter()
@post_answer.post('/question/result',description='''
1.该接口为用户端接口，如果前端本地存有该用户user_id则应当传入，若不传入，接口会自动生成新的user_id并返回，前端请存储该id\n
2.需要传查询参数：program_id\n
3.请求体格式：\n
\t{\n
  \t"题目1的question_id": "题目1用户答案",\n
  \t"题目2的question_id": "题目2用户答案",\n
  \t"题目3的question_id": "题目3用户答案",\n
  \t......\n
\t}\n
3.响应体格式：\n
\t{\n
  \t"题目1的question_id": "CORRECT/INCORRECT|正确选项",\n
  \t"题目2的question_id": "CORRECT/INCORRECT|正确选项",\n
  \t"题目3的question_id": "CORRECT/INCORRECT|正确选项",\n
  \t......\n
\t}\n
''')
async def answer_post(program_id: str, player: PlayerDep, answers: Dict[str, str], db: Session = Depends(get_db)):
    questions = db.query(Question).filter(Question.program_id == program_id).all()
    pgm = db.query(Program).filter(Program.program_id == program_id).first()
    records = db.query(Record).filter(and_(Record.program_id == program_id, Record.user_id == player.user_id)).all()
    if records:
        raise HTTPException(status_code=401, detail="You Have Already Finished This Program")
    if not questions:
        raise HTTPException(status_code=404, detail="Question not found")
    correctNum = 0
    incorrectNum = 0
    msgDict = {}
    if pgm.program_type == (program_types.COMPREHENSION_TEST or program_types.YOU_KNOW_ME_BEST):
        for question in questions:



            for key, value in answers.items():
                if key == question.question_id and check_multiple_choice(correct_answer=question.correct_option, user_answer=value):
                    msg = "CORRECT"+"|"+str(question.correct_option)
                    msgDict[key] = msg
                    correctNum += 1
                elif key == question.question_id and not check_multiple_choice(correct_answer=question.correct_option, user_answer=value):
                    msg = "INCORRECT"+"|"+str(question.correct_option)
                    msgDict[key] = msg
                    incorrectNum += 1
    elif pgm.program_type == program_types.YOU_DRAW_I_GUESS:
        for question in questions:
            for key, value in answers.items():
                if key == question.question_id and question.correct_option == value:
                    msg = "CORRECT"+"|"+str(question.correct_option)
                    msgDict[key] = msg
                    correctNum += 1
                elif key == question.question_id and question.correct_option != value:
                    msg = "INCORRECT"+"|"+str(question.correct_option)
                    msgDict[key] = msg
                    incorrectNum += 1
    grade = 100*correctNum/pgm.question_number

    addRecord = Record(
        record_id=str(uuid.uuid4()),
        program_id=program_id,
        user_id=player.user_id,
        record_type=pgm.program_type,
        grade=grade
    )
    db.add(addRecord)
    pgm.finish_number += 1
    db.commit()
    msgDict["record_id"] = addRecord.record_id
    return JSONResponse(content=msgDict)