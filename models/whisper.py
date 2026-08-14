import whisper

model = whisper.load_model("tiny")

def speech_to_text(audio_path: str):

    result = model.transcribe(
        audio_path
    )

    return result["text"]

    