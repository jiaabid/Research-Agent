from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
model= os.getenv("MODEL_NAME")
client = genai.Client(api_key=API_KEY)

def content_generator(content,config):
    response = client.models.generate_content(
        model=model, 
        contents=content,
        config=config,
    )
    return response
