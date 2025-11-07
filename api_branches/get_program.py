from fastapi import APIRouter, Depends,HTTPException
from database import get_db,Session,Program, program_types
from sqlalchemy import and_
from get import PlayerDep


get_program=APIRouter()
@get_program.get("/{program_id}",description='''
program_id作为路径参数存在以下两种传入模式：\n
1.若program_id为具体某个项目的program_id则返回项目详细信息\n
2.若program_id参数为show-mine则返回当前Authorization(必需)对应的管理员创建的所有项目的预览
''')
async def getProgram(creator:PlayerDep, program_id:str="show-all", program_type: program_types = program_types.COMPREHENSION_TEST, db:Session=Depends(get_db)):

    if  program_id=="show-all" :
        program_all = db.query(Program).filter(and_(creator.user_id == Program.creator_id, program_type == Program.program_type)).all()
        if not program_all:
            raise HTTPException(status_code=404, detail="Program not found")
        else:
            outputList=[]
            for prog in program_all:
                prodict={"event_id": prog.program_id,
                "creator_id":prog.creator_id,
                "event_name": prog.program_name,
                "description": prog.description,
                "event_type":prog.program_type,
                "question_number": prog.question_number,
                "finish_number": prog.finish_number,
                "correct_goal": prog.correct_goal,
                }
                outputList.append(prodict)
            return outputList
    elif program_id:
        result = db.query(Program).filter(and_(program_id == Program.program_id, creator.user_id == Program.creator_id)).first()
        if not result:
            raise HTTPException(status_code=404,detail="Program not found")
        return result