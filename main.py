import copy
import json
import random
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from models.api import Answer, AnswerResponse

with open('questions.json', 'r') as file:
    questions = json.load(file)

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get('/', response_class=HTMLResponse)
async def root(request: Request):
    index = random.randint(0, len(questions) - 1)
    question = copy.deepcopy(questions[index])
    question['id'] = index
    del question['answer']
    return templates.TemplateResponse(request=request, name='index.html',
        context=question)

@app.post('/question/{id_}/answer')
async def submit_answer(id_:int, answer: Answer):
    question = questions[id_]
    if answer.text == question['answer']:
        return AnswerResponse(correct=True)
    else:
        return AnswerResponse(correct=False)
