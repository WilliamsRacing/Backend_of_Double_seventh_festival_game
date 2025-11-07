from fastapi import APIRouter,HTTPException,Depends,Form,Request, Header, UploadFile, File
from starlette import status
from fastapi.responses import PlainTextResponse
from model import UserLog, UserOut
from database import get_db,Session,Question
from get import PlayerDep, update_something
from utils import upload_to_minio_question, get_question_img_url
from fastapi import HTTPException, UploadFile
from setting import setting
from logger import logger

upload_image = APIRouter()

@upload_image.put("/question", response_class=PlainTextResponse, summary="修改你画我猜图像")
async def update_question_image(question_id: str, session: Session = Depends(get_db), image: UploadFile = File(...)):
    """返回新的头像链接"""
    question_info = session.get(question_id)

    try:
        avatar_path = await upload_to_minio_question(program_id=question_info.program_id, question_id=question_id, file=image)
        if update_something(session, Question, question_id, "img_url", avatar_path):
            return get_question_img_url(avatar_path)
    except Exception as e:
        logger.error(e)
        raise HTTPException(status_code=503, detail=str(e))





































# from fastapi import APIRouter,UploadFile
# import requests
# from requests_toolbelt import MultipartEncoder
# image_upload = APIRouter()
# @image_upload.post('/upload')
# async def upload_file(images: UploadFile):
#     cookie = '''
#     ip_ck=5sOD7/32j7QuMTQyODcxLjE3Mzg2Nzk5MDY%3D; lv=1738679906; vn=1; zol_userid=lf49rt; last_userid=lf49rt; zol_check=1702797104; zol_sid=59980249; zol_cipher=b05c584fa6df428910831452640bf24a; zol_sysnc=32400f1ae449d4cab3704f644fbb19e3; questionnaire_pv=1738627205
#     '''.replace("\r", "").replace("\n", "").replace(" ", "").encode('utf-8')
#     header = {
#         "Cookie": cookie,
#         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:103.0) Gecko/20100101 Firefox/103.0"
#     }
#
#     data = MultipartEncoder(fields={
#         "myPhoto": (
#             images.filename, images.file, images.content_type)})#仅限jpg与png格式
#     header['Content-Type'] = data.content_type
#     image_url=requests.post('https://my.zol.com.cn/index.php?c=Ajax_User&a=uploadImg', headers=header, data=data).json()[
#               'url']
#     return image_url

