from fastapi import FastAPI
from pydantic import BaseModel
from ai_service import rewrite_text

app = FastAPI()

class TextItem(BaseModel):
    text: str

@app.post("/rewrite")
def rewrite(data: TextItem):
    result = rewrite_text(data.text)
    return {"rewritten_text": result}