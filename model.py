from pydantic import BaseModel
from datetime import datetime
from typing import Optional,List,Dict

import database
from database import program_types
from uuid import UUID
class UserBase(BaseModel):
    username: str
    secret_signal: str
    mate: Optional[str] = None
class UserLog(BaseModel):
    username: str
    secret_signal: str
class UserOut(UserBase):
    user_id: str

class UserSignal(BaseModel):
    secret_signal: str
    class Config:
        from_attributes = True

class EventBase(BaseModel):

    program_id: str
    program_type: program_types


class EventFind(BaseModel):
    creator_id: str
    program_type: program_types

class EventCreate(BaseModel):
    program_name: str
    program_type: program_types
    correct_goal: Optional[int] = 1

class EventChange(BaseModel):
    program_name: str
    program_type: program_types
    description: Optional[str] = None
    correct_goal: Optional[int] = 1
class EventGet(BaseModel):
    event_id: str
    creator_id: str
    event_name: str
    description: Optional[str] = None
    start_date: datetime
    end_date: datetime
    event_type: program_types
    deli_location: Optional[str]
    deli_time: datetime
    prize_number:int
    question_number:int
    correct_goal: int
    correct_rate:float

class QuizQuestion(BaseModel):
    question_text: str
    correct_option: str
    class Config:
        from_attributes = True

class QuestionRequest(BaseModel):
    question : QuizQuestion
class QuizQuestionChange(QuizQuestion):
    pass

class QuizQuestionSubmit(QuizQuestion):
    question_id: str
    submit_answer: str
class QuizQuestionOut(BaseModel):
    question_text: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
class RecordBase(BaseModel):

    user_name: str
    program_id: str
    record_type: program_types
    created_time: datetime
    updated_time: datetime
    record_details: str
class RecordCreate(RecordBase):
    pass
class RecordOut(RecordBase):


    record_id: str

class OptionBase(BaseModel):
    question_id: str
    option_text: str
