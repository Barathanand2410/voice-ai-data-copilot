from app.services.stt_service import transcribe_audio

text = transcribe_audio("test_audio.wav")

print(text)