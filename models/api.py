import pydantic

class Answer(pydantic.BaseModel):
    text: str

class AnswerResponse(pydantic.BaseModel):
    correct: bool

