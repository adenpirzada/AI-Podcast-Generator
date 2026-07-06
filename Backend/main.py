import os
import shutil

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from pdf_parser import PDFParser
from podcast_service import PodcastService


app = FastAPI(title="AI Podcast Generator")

# -----------------------
# CORS
# -----------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------
# Create uploads folder
# -----------------------

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# -----------------------
# Initialize Services
# -----------------------

pdf_parser = PDFParser()
podcast_service = PodcastService()

# -----------------------
# Routes
# -----------------------

@app.get("/")
def home():
    return {
        "message": "AI Podcast Generator API Running Successfully!"
    }


@app.post("/generate-podcast")
async def generate_podcast(file: UploadFile = File(...)):

    # Check PDF
    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file."
        )

    try:

        # Save uploaded PDF
        file_path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Extract PDF text
        pages = pdf_parser.parse_pdf(file_path)

        document_text = ""

        for page in pages:
            document_text += page["text"] + "\n"

        # Generate podcast
        podcast = podcast_service.generate_podcast(
            document_text
        )

        return {
            "podcast": podcast
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )