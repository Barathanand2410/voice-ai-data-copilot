from app.services.tts_service import generate_speech

file_path = generate_speech("Found 3 customers")

print(file_path)