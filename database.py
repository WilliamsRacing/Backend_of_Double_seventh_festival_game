from sqlalchemy import String, Text, ForeignKey, create_engine, Column, CHAR, Enum, Float
from sqlalchemy.sql import func
from sqlalchemy.dialects.mysql import TINYINT
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship, sessionmaker, Mapped, mapped_column, declarative_base, Relationship
from typing_extensions import Annotated
import datetime
from setting import setting
import uuid
from enum import Enum as em
engine = create_engine(setting.DATABASE_URL, pool_pre_ping=True)
Base = declarative_base()

# timeStamp=Annotated[str,mapped_column(nullable=False,server_default=func.current_timestamp())]
# unique_index_str=Annotated[str,mapped_column(String(255),nullable=False,unique=True,index=True)]
# idModel=Annotated[str,mapped_column(primary_key=True,nullable=False,index=True,default=str(uuid.uuid4()))]
# _text_=Annotated[str,mapped_column(Text,nullable=True)]

class Question_Come_Out_state(em):
    YES = "已出题"
    NO = "未出题"

class program_types(em):
    COMPREHENSION_TEST = "了解度测试"
    YOU_DRAW_I_GUESS = "你画我猜"
    YOU_KNOW_ME_BEST = "心有灵犀"



#管理员名单
'''class AdminInfo(Base):
    __tablename__ = "AdminInfo"

    admin_id =Column(CHAR(36),primary_key=True,nullable=False,index=True,default=uuid.uuid4)
    username : Mapped[str] =mapped_column(String(255),nullable=False,unique=True,index=True)
    email : Mapped[str] =mapped_column(String(255),nullable=False,unique=True,index=True)
    district=Column(Enum(school_district),nullable=False)
    QQ: Mapped[str] =mapped_column(String(50),nullable=True,unique=True)
    Wechat:Mapped[str] =mapped_column(String(50),nullable=True,unique=True)
    password_hash : Mapped[str] =mapped_column(String(255))
    refresh_key : Mapped[str] =mapped_column(String(6),nullable=True)
    created_time : Mapped[datetime.datetime] =mapped_column(nullable=False,default=datetime.datetime.now(datetime.UTC))
    updated_time : Mapped[datetime.datetime] =mapped_column(default=datetime.datetime.now(datetime.UTC), onupdate=datetime.datetime.now(datetime.UTC))

    program=relationship("Program",backref="admin_info",cascade="all,delete-orphan")'''

#新用户名单
'''
1.主键uuid
2.username
3.password_hash
4.暗号 secret_signal
5.是否出题 Question_Finish_State
'''

class UserInfo(Base):
    __tablename__ = "UserInfo"

    user_id = Column(CHAR(36), primary_key=True, nullable=False, index=True, default=uuid.uuid4)
    username: Mapped[str] = mapped_column(String(255), nullable=False)
    secret_signal: Mapped[str] = mapped_column(String(255), nullable=True, unique=True)
    mate = Column(CHAR(36), nullable=True, default=None)
    avatar_path = Column(String(255), nullable=True, default=setting.MINIO_USER_DEFAULT_AVATAR)

    program = relationship("Program", backref="user_program", cascade="all,delete-orphan")


# 题库项目表

class Program(Base):
    __tablename__ = "Program"

    program_id = Column(CHAR(36),primary_key=True, nullable=False, index=True, default=uuid.uuid4)
    program_name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text, nullable=True)
    finish_number: Mapped[int] = mapped_column(nullable=False, default=0)
    program_type = Column(Enum(program_types), nullable=False)
    question_number: Mapped[int] = mapped_column(nullable=False, default=0)
    correct_goal: Mapped[int] = mapped_column(nullable=False, default=1)
    creator_id = Column(CHAR(36), ForeignKey('UserInfo.user_id',ondelete="CASCADE"), nullable=False)
    created_time: Mapped[datetime.datetime] = mapped_column(nullable=False, default=datetime.datetime.now(datetime.UTC))
    updated_time: Mapped[datetime.datetime] = mapped_column(default=datetime.datetime.now(datetime.UTC), onupdate=datetime.datetime.now(datetime.UTC))

    questions = relationship("Question", lazy=False, backref="question_program", cascade='all, delete-orphan')
    records = relationship("Record", lazy=False, backref="record_program", cascade='all, delete-orphan')


# 问答题目表
class Question(Base):
    __tablename__ = "Question"

    question_id = Column(CHAR(36), primary_key=True, nullable=False, index=True, default=uuid.uuid4)
    program_id = Column(CHAR(36), ForeignKey("Program.program_id", ondelete="CASCADE"), nullable=False)
    img_url = Column(CHAR(255), nullable=True, default=None)
    question_text: Mapped[str] = mapped_column(Text, nullable=True, default="请猜出图片中的东西是什么")
    correct_option: Mapped[str] = mapped_column(String(255), nullable=False)

    options = relationship("Option", lazy=False, backref="question-option", cascade="all, delete-orphan")

class Option(Base):
    __tablename__ = "Option"
    option_id = Column(CHAR(36), primary_key=True, nullable=False, index=True, default=uuid.uuid4)
    question_id = Column(CHAR(36), ForeignKey("Question.question_id", ondelete="CASCADE"), nullable=False)
    option_order = Column(CHAR(1), nullable=False)
    option_text = Column(Text, nullable=False)



# 参与记录表
class Record(Base):
    __tablename__ = "Record"

    record_id = Column(CHAR(36), primary_key=True, nullable=False, index=True, default=uuid.uuid4)
    program_id = Column(CHAR(36), ForeignKey("Program.program_id", ondelete="CASCADE"))
    user_id = Column(CHAR(36), ForeignKey("UserInfo.user_id", ondelete="CASCADE"))
    record_type = Column(Enum(program_types), nullable=False)
    record_details: Mapped[str] = mapped_column(Text, nullable=True)
    grade: Mapped[float] = mapped_column(Float, nullable=False)
    created_time: Mapped[datetime.datetime] = mapped_column(nullable=False, default=datetime.datetime.now(datetime.UTC))
    updated_time: Mapped[datetime.datetime] = mapped_column(default=datetime.datetime.now(datetime.UTC), onupdate=datetime.datetime.now(datetime.UTC))







Base.metadata.create_all(engine)
Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()
