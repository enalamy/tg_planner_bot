from faster_whisper import WhisperModel

# 1. Load the model (Options: "tiny", "base", "small", "medium", "large-v3")
# You can specify device="cpu" or device="cuda"
model_size = "medium"
model = WhisperModel(model_size, device="cpu", compute_type="int8")

# 2. Transcribe the audio file
# 'segments' is a generator; transcription starts as you iterate through it
segments, info = model.transcribe(r"C:\Users\zheny\Downloads\audio_2026-05-19_14-39-15.ogg", beam_size=5)

print(f"Detected language '{info.language}' with probability {info.language_probability:.2f}")
voice_text = ""
# 3. Print the transcribed text with timestamps
for segment in segments:
    voice_text += segment.text + " "

print(voice_text)