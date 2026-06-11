from pydantic import BaseModel


class Question(BaseModel):
    session_id: str
    message: str

class Answer(BaseModel):
    message: str
