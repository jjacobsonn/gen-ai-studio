"""
Backend api for image generation
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#Use pydantic to validate the user input
class TextInput(BaseModel):
    text: str

#app post that repeats the users input
@app.post("/echo")
async def echo_text(input_data: TextInput):
    return {"User Input": input_data.text}

#basic app get that returns hello world
@app.get("/")
async def hello_world():
    return {"message": "Hello World"}

# TODO: Michael setup fastapi endpoint
