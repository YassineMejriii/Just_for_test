from recognizers.gemini_recognizer import GeminiRecognizer
from core.config import config

recognizer = GeminiRecognizer(
    api_key=config.gemini_api_key,
    model_name="models/gemini-2.0-flash"
)

result = recognizer.recognize("img.jpg")
print(result)
