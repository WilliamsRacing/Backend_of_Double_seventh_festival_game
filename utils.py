import uuid
from fastapi import Depends, Form
from minio import Minio
from minio.error import S3Error
from fastapi import HTTPException, UploadFile, File
from setting import setting
from logger import logger
from typing import Annotated, Optional

# 创建MinIO客户端
minio_client = Minio(setting.MINIO_ENDPOINT, setting.MINIO_ACCESS_KEY, setting.MINIO_SECRET_KEY, secure=False)


async def upload_to_minio(userid: str, file: UploadFile) -> str:
    """
    上传文件到MinIO
    :param userid: 用户ID
    :param file: 上传的文件
    :return: 对象名称
    """
    try:
        # 构建对象名称
        file_ext = file.filename.split('.')[-1]
        object_name = f"avatar/{str(userid)}.{file_ext}"

        # 上传文件
        result = minio_client.put_object(
            bucket_name=setting.MINIO_BUCKET_NAME,
            object_name=object_name,
            data=file.file,
            length=file.size,
            content_type=file.content_type,
            metadata={"filename": file.filename}
        )
        logger.info(f"{userid} uploaded {object_name}")
        return result.object_name
    except S3Error as e:
        logger.error(f"An error occurred when uploading to minio\n{e}")
        raise HTTPException(status_code=503, detail=str(e))


def get_avatar_url(avatar_path: str) -> str:
    """
    获取头像的预签名URL
    :param avatar_path: 头像对象名称
    :return: 预签名URL
    """
    try:
        url = minio_client.get_presigned_url(
            method="GET",
            bucket_name=setting.MINIO_BUCKET_NAME,
            object_name=avatar_path,
            expires=setting.minio_valid_time
        )
        return url
    except S3Error as e:
        logger.error(f"An error occurred when getting {avatar_path}\n{e}")
        raise HTTPException(status_code=503, detail=str(e))


async def upload_to_minio_question(program_id: str, question_id: str = None, file: UploadFile | str = None) -> str:
    """
    上传文件到MinIO
    :param userid: 用户ID
    :param file: 上传的文件
    :return: "{对象名称}||{program_id}||{question_id}"
    """
    if not question_id:
        question_id = str(uuid.uuid4())
    if not file:
        return f"{None}||{program_id}||{question_id}"
    try:
        # 构建对象名称
        file_ext = file.filename.split('.')[-1]
        object_name = f"question/{str(program_id)}/{str(question_id)}.{file_ext}"

        # 上传文件
        result = minio_client.put_object(
            bucket_name=setting.MINIO_BUCKET_NAME,
            object_name=object_name,
            data=file.file,
            length=file.size,
            content_type=file.content_type,
            metadata={"filename": file.filename}
        )
        logger.info(f"{question_id} uploaded {object_name}")
        return f"{result.object_name}||{program_id}||{question_id}"
    except S3Error as e:
        logger.error(f"An error occurred when uploading to minio\n{e}")
        raise HTTPException(status_code=503, detail=str(e))

QuestionDeps = Annotated[str, Depends(upload_to_minio_question)]

def get_question_img_url(img_path: str) -> str:
    """
    获取头像的预签名URL
    :param avatar_path: 头像对象名称
    :return: 预签名URL
    """
    try:
        url = minio_client.get_presigned_url(
            method="GET",
            bucket_name=setting.MINIO_BUCKET_NAME,
            object_name=img_path,
            expires=setting.minio_valid_time
        )
        return url
    except:
        return "None"
        # logger.error(f"An error occurred when getting {img_path}\n{e}")
        # raise HTTPException(status_code=503, detail=str(e))

async def minio_delete(*, bucket_name: str, object_name: str = None, mode: bool = False, prefix: str = None):
    if not mode:
        try:
            minio_client.remove_object(bucket_name, object_name)
        except S3Error as e:
            logger.error(f"An error occurred when deleting {object_name}\n{e}")
            raise HTTPException(status_code=503, detail=str(e))

    elif mode:
        try:
            delete_object_list = map(
                lambda x: x.object_name,
                minio_client.list_objects(bucket_name, prefix, recursive=True)
            )

        except Exception as e:
            logger.error(f"An error occurred when deleting {object_name}\n{e}")
            raise HTTPException(status_code=503, detail=str(e))

        try:
            errors = minio_client.remove_objects(bucket_name, delete_object_list)
            for error in errors:
                logger.error(f"DELETE FAIL, REASON: {error.code}")
        except S3Error as exc:
            logger.error(f"An error occurred when deleting {object_name}\n{exc}")
            raise HTTPException(status_code=503, detail=str(exc))