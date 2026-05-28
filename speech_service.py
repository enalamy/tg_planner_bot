from faster_whisper import WhisperModel

def transcribe_audio(file_path):
    model = WhisperModel("small", device="cpu", compute_type="int8")

    segments, _ = model.transcribe(file_path, language="ru", beam_size=1, vad_filter=True)
    voice_text = ""

    for segment in segments:
        voice_text += segment.text + " "
    return voice_text
