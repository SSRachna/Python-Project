from pathlib import Path
import shutil

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import HTMLResponse

from extract_text import extract_text_from_pdf
from predict_questions import (
    predict_repeated_questions,
    clean_text,
    split_into_questions,
)


BASE_DIR = Path(__file__).resolve().parent

TEMPLATE_PATH = BASE_DIR / "templates" / "index.html"
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

app = FastAPI(title="AI Question Predictor")


@app.get("/", response_class=HTMLResponse)
async def home():
    return HTMLResponse(TEMPLATE_PATH.read_text(encoding="utf-8"))


@app.post("/upload/")
async def upload_files(files: list[UploadFile] = File(...)) -> dict:
    if not files:
        raise HTTPException(status_code=400, detail="Please upload at least one PDF file.")

    saved_files = []
    papers_text = []
    extracted_questions = []

    for file in files:
        if file.content_type != "application/pdf":
            raise HTTPException(status_code=400, detail=f"{file.filename} is not a PDF file.")

        file_path = UPLOAD_DIR / file.filename
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        saved_files.append(file.filename)

        text = extract_text_from_pdf(str(file_path))
        papers_text.append(text)

        questions = split_into_questions(clean_text(text))
        extracted_questions.append({
            "file": file.filename,
            "question_count": len(questions),
            "questions": questions[:20]
        })

    predicted_repeated_questions = predict_repeated_questions(papers_text)

    return {
        "uploaded": saved_files,
        "predicted_repeated_questions": predicted_repeated_questions,
        "extracted_questions": extracted_questions,
    }
