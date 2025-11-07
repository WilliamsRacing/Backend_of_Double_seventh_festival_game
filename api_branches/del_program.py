from fastapi import APIRouter, Depends, HTTPException
from database import get_db, Session, Program, program_types
from setting import setting
from utils import minio_delete
program_del = APIRouter()
@program_del.delete("/delete-program/{program_id}")
async def delete_program(program_id: str, db: Session = Depends(get_db)):
    program_info = db.query(Program).filter(program_id == Program.program_id).first()
    if not program_info:
        raise HTTPException(status_code=404, detail="Program not found")
    if program_info.program_type == program_types.YOU_DRAW_I_GUESS:
        await minio_delete(bucket_name=setting.MINIO_BUCKET_NAME, mode=True, prefix=f"question/{program_id}/")
    db.delete(program_info)
    db.commit()
    return {"message": f"Program:{program_id} deleted"}