from fastapi import FastAPI, UploadFile, File, Form
import shutil
from pdf_utils import extract_pages
from workflow import build_graph

app = FastAPI()
graph = build_graph()

@app.post("/api/process")
async def process_claim(
    claim_id: str = Form(...),
    file: UploadFile = File(...)
):
    file_path = f"/tmp/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    pages = extract_pages(file_path)

    result = graph.invoke({
        "claim_id": claim_id,
        "pages": pages
    })

    return result["final_output"]
