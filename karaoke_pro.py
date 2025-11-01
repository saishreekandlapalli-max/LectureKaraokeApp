import os
import time
import tempfile
import threading
import pygame
from gtts import gTTS
from tkinter import Tk, Label, Button, filedialog, StringVar
import PyPDF2


# -------------------------------
# CONFIGURATION
# -------------------------------
BACKGROUND_MUSIC = "Aeris - Find a Path (freetouse.com).mp3"  # optional
READ_DELAY = 1.5


# -------------------------------
# TEXT TO SPEECH FUNCTION
# -------------------------------
from playsound import playsound

def speak_line(line: str):
    """Speak a single line aloud using Google TTS (safe for background music)."""
    try:
        temp_filename = os.path.join(os.getcwd(), "tts_temp.mp3")
        tts = gTTS(text=line, lang="en")
        tts.save(temp_filename)

        # Play sound without interfering with pygame background music
        playsound(temp_filename, block=True)

        if os.path.exists(temp_filename):
            os.remove(temp_filename)
    except Exception as e:
        print("Speech error:", e)



# -------------------------------
# BACKGROUND MUSIC
# -------------------------------
def start_music():
    if os.path.exists(BACKGROUND_MUSIC):
        try:
            pygame.mixer.init()
            pygame.mixer.music.load(BACKGROUND_MUSIC)
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play(-1)
            print("🎵 Background music ON")
        except Exception as e:
            print("Music error:", e)


def stop_music():
    try:
        pygame.mixer.music.stop()
        pygame.mixer.quit()
        print("🔇 Music stopped")
    except:
        pass


# -------------------------------
# PDF READING
# -------------------------------
def read_pdf_lines(pdf_path):
    lines = []
    try:
        with open(pdf_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    for line in text.split("\n"):
                        line = line.strip()
                        if line:
                            lines.append(line)
    except Exception as e:
        print("PDF read error:", e)
    return lines


# -------------------------------
# GUI LOGIC
# -------------------------------
def start_gui():
    root = Tk()
    root.title("Lecture Karaoke 🎧")
    root.geometry("800x400")

    label_text = StringVar()
    label_text.set("Welcome to Lecture Karaoke!\nSelect a lecture PDF to begin.")
    label = Label(root, textvariable=label_text, wraplength=750, justify="center", font=("Arial", 13))
    label.pack(pady=40)

    current_index = {"i": 0}
    lines = []

    def choose_file():
        pdf_file = filedialog.askopenfilename(title="Select Lecture PDF", filetypes=[("PDF Files", "*.pdf")])
        if pdf_file:
            lines.clear()
            lines.extend(read_pdf_lines(pdf_file))
            if not lines:
                label_text.set("No readable text found in this PDF.")
                return
            start_music()
            current_index["i"] = 0
            label_text.set(f"🎤 Slide 1 of {len(lines)}\n{lines[0]}")
            threading.Thread(target=speak_line, args=(lines[0],), daemon=True).start()

    def next_slide():
        if lines and current_index["i"] < len(lines) - 1:
            current_index["i"] += 1
            i = current_index["i"]
            label_text.set(f"🎤 Slide {i+1} of {len(lines)}\n{lines[i]}")
            threading.Thread(target=speak_line, args=(lines[i],), daemon=True).start()

    def prev_slide():
        if lines and current_index["i"] > 0:
            current_index["i"] -= 1
            i = current_index["i"]
            label_text.set(f"🎤 Slide {i+1} of {len(lines)}\n{lines[i]}")
            threading.Thread(target=speak_line, args=(lines[i],), daemon=True).start()

    Button(root, text="📂 Select PDF", command=choose_file, font=("Arial", 12), bg="#3498DB", fg="white", width=12).pack(pady=10)
    Button(root, text="⬅ Previous", command=prev_slide, font=("Arial", 11), bg="#5DADE2", fg="white", width=10).pack(side="left", padx=70, pady=20)
    Button(root, text="Next ➡", command=next_slide, font=("Arial", 11), bg="#58D68D", fg="white", width=10).pack(side="right", padx=70, pady=20)
    Button(root, text="🔇 Stop Music", command=stop_music, font=("Arial", 10), bg="#E74C3C", fg="white").pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    start_gui()
