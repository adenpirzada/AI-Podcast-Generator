import os
from dotenv import load_dotenv
from google import genai
from podcast_templates import PODCAST_PROMPT
load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")
model=os.getenv("GEMINI_MODEL")
client=genai.Client(api_key=gemini_api_key)
class PodcastService:
    def __init__(self):
        self.model=model
    def generate_podcast(self,document_text):
            prompt=PODCAST_PROMPT.format(text=document_text)
            response=client.models.generate_content(model=self.model,contents=prompt)
            return response.text
