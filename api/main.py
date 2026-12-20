import os
import tempfile

from dotenv import load_dotenv
from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel

from llm.providers import ask
from parser.file_parser import parse_file

load_dotenv()

app = FastAPI(title="Ops Tech Builder API")


class SummarizeRequest(BaseModel):
    text: str
    provider: str = "openai"


@app.post("/summarize")
def summarize(request: SummarizeRequest):
    prompt = f"Summarize the following text in 2-3 sentences:\n\n{request.text}"
    try:
        summary = ask(request.provider, prompt)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"provider": request.provider, "summary": summary}


@app.post("/upload_file")
async def upload_file(file: UploadFile = File(...)):
    suffix = os.path.splitext(file.filename)[-1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(await file.read())
        path = tmp.name
    try:
        return {"records": parse_file(path)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        os.remove(path)
