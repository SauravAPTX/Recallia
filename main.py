from config.init_models import clip_model, clip_processor, gemini_client, pc
from config.config import GEMINI_API_KEY, PINECONE_API_KEY, PINECONE_ENV, INDEX_NAME, DIMENSION, device
from routes.route import upload_image_logic
from fastapi import FastAPI, UploadFile, File
from typing import List

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Server is running successfully!"}

@app.get("/status")
def status():
    return {
        "device": device,
        "gemini_api_connected": bool(GEMINI_API_KEY),
        "pinecone_api_connected": bool(PINECONE_API_KEY),
        "index_name": INDEX_NAME,
        "dimension": DIMENSION,
    }


@app.post("/upload-image")
async def upload_image(files: List[UploadFile] = File(...)):
    upload_image_logic(files)
    return {"uploaded_files": '4040'}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)