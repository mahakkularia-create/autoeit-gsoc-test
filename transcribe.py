import whisper

model = whisper.load_model("base")

audio_file = "038011_EIT-1A.mp3"

result = model.transcribe(audio_file)

print(result["text"])
