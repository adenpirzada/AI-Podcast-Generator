# 🎙 AI Podcast Generator

An AI-powered web application that transforms PDF documents into engaging podcast conversations using Google's Gemini API.

The application extracts text from uploaded PDF files, generates a natural podcast-style conversation using a Large Language Model (LLM), converts the script into speech, and provides both transcript and downloadable audio through a modern web interface.

---

# ✨ Features

- 📄 Upload PDF documents
- 🤖 AI-generated podcast conversation
- 🎙 AI Text-to-Speech generation
- 📝 Transcript viewer
- 🎧 Built-in audio player
- 📥 Download generated podcast
- 💜 Modern responsive interface

---

# 🛠 Tech Stack

### Backend

- Python
- FastAPI
- Google Gemini API
- PyMuPDF
- Uvicorn

### Frontend

- HTML5
- CSS3
- JavaScript

---

# ⚙️ Application Workflow

```
Upload PDF
      │
      ▼
Extract Text
      │
      ▼
Generate Podcast Script using Gemini
      │
      ▼
Convert Script into Audio
      │
      ▼
Display Transcript
      │
      ▼
Play or Download Podcast
```

---

# 📂 Project Structure

```
AI-Podcast-Generator
│
├── Backend
│   ├── main.py
│   ├── pdf_parser.py
│   ├── podcast_service.py
│   ├── tts_service.py
│   ├── requirements.txt
│   └── .env
│
├── Frontend
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── uploads
├── outputs
└── README.md
```

---

# 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Podcast-Generator.git
```

### Navigate to the project

```bash
cd AI-Podcast-Generator
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```env
GEMINI_API_KEY=YOUR_API_KEY
GEMINI_MODEL=gemini-2.5-flash
GEMINI_TTS_MODEL=gemini-3.1-flash-tts
```

### Run the backend

```bash
uvicorn main:app --reload
```

### Launch the frontend

Open:

```
Frontend/index.html
```

or use Live Server in VS Code.

---

# 🎯 Current Capabilities

- Convert PDF documents into AI-generated podcast scripts.
- Generate AI narration using Gemini Text-to-Speech.
- Display podcast transcript.
- Play generated audio directly in the browser.
- Download generated podcast audio.

---

# ⚠️ Known Limitations

- Uses the Google Gemini free-tier Text-to-Speech API.
- Long podcast generation may experience reduced voice quality due to API limitations.
- Audio generation speed depends on document size and API response time.
- Podcasts are stored locally; cloud storage and user accounts are not yet implemented.

---

# 🔮 Future Improvements

- Multiple podcast styles (Professional, Casual, Educational, Storytelling)
- Multi-speaker AI voices
- Podcast history
- AI-generated podcast summaries
- Chapter generation
- Podcast cover generation
- User authentication
- Cloud deployment
- Database integration

---

# 📚 What I Learned

This project helped me gain practical experience in:

- Building REST APIs with FastAPI
- Integrating Large Language Models (LLMs)
- Prompt engineering
- AI Text-to-Speech
- PDF parsing and text extraction
- Frontend and backend integration
- API debugging and error handling
- End-to-end AI application development

---

# 👨‍💻 Author

**Aden Pirzada**

Bachelor of Science in Computer Science

**Interests**

- Artificial Intelligence
- Machine Learning
- Data Science
- Python Development
- FastAPI
- Generative AI

---

⭐ If you found this project interesting, consider giving it a star!
