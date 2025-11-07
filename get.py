from fastapi import Request, Response, Depends
from setting import Setting
from hashlib import sha256
from database import Session, UserInfo, get_db
from typing import Annotated, Type, Any
from uuid import uuid4
from datetime import datetime, timedelta, timezone
import logging
from api_branches.user_register import login_user
setting = Setting()
logger = logging.getLogger(__name__)
def get_player(
    request: Request, response: Response, session: Session = Depends(get_db)
) -> UserInfo | Type[UserInfo]:
    player_id = str(request.cookies.get("hdff_id"))
    if player_id:
        player = session.get(UserInfo, player_id)
        if player:
            return player
    player = login_user(session)
    logger.info(f"New player: {player.user_id} {player.username}")
    response.set_cookie(
        "hdff_id",
        str(player.user_id),
        httponly=True,
        expires=datetime.now(timezone.utc) + timedelta(days=365),
    )
    return player


PlayerDep = Annotated[UserInfo, Depends(get_player)]



def create_uuid(user_id:str=None):
    if not user_id:
        return str(uuid4())
    else:
        return user_id


def generate_device_id(request: Request) -> str:
    """生成基于用户设备的唯一标识"""
    user_agent = request.headers.get("user-agent", "")
    ip_address = request.client.host if request.client else "unknown"

    # 使用哈希创建设备ID
    device_hash = sha256(f"{user_agent}_{ip_address}".encode()).hexdigest()
    return device_hash[:32]


def update_something(session: Session, table, primary_key: Any, field: str,
                            new_value: Any) -> bool:
    """
    :param session: SQLAlchemy 的 Session 对象
    :param table: SQLAlchemy 表模型类
    :param primary_key: 主键值，用于定位记录
    :param field: 要更新的字段名
    :param new_value: 新的字段值
    :return: 更新是否成功
    """
    record = session.get(table, primary_key)
    if not record:
        raise ValueError(f"No record found with primary key {primary_key} in table '{table.__tablename__}'.")

    setattr(record, field, new_value)
    session.commit()
    return True


def check_multiple_choice(*, correct_answer: str, user_answer: str) -> bool:
    """
    检查多选题答案是否正确（忽略选项顺序）

    参数:
    correct_answer -- 正确答案字符串（如 "ABD"）
    user_answer -- 用户答案字符串（如 "BAD"）
    case_sensitive -- 是否区分大小写（默认不区分）

    返回:
    bool -- 用户答案是否正确
    """

    correct_answer = correct_answer.upper()
    user_answer = user_answer.upper()
    # 移除重复字符（确保选项唯一性）
    def unique_chars(s):
        seen = set()
        return ''.join(c for c in s if not (c in seen or seen.add(c)))

    # 标准化答案（排序去重）
    normalized_correct = ''.join(sorted(unique_chars(correct_answer)))
    normalized_user = ''.join(sorted(unique_chars(user_answer)))

    # 比较标准化后的答案
    return normalized_correct == normalized_user



