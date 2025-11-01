from gtts import gTTS
import tempfile, os, traceback

print("Testing gTTS generation...")
text = "Hello Sai, this is a Google Text to Speech system check."

try:
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    tts = gTTS(text=text, lang="en")
    tts.save(tmp.name)
    print("✅ MP3 saved at:", tmp.name)
    print("File size:", os.path.getsize(tmp.name), "bytes")
except Exception as e:
    print("❌ gTTS failed:")
    traceback.print_exc()
else:
    print("Try opening that file manually in your music player.")
