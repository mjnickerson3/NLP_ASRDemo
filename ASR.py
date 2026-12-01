"""
ASR.py
Student Starter Template
Automatic Speech Recognition (ASR) Demo

Instructions:
- Complete all TODO sections
- Load a Whisper model
- Transcribe an audio file
- Print the transcription result
"""

import whisper

# -----------------------------
# SETTINGS
# -----------------------------
AUDIO_FILE = "speech.wav"

# -----------------------------
# LOAD MODEL
# -----------------------------
def load_model():
    """
    Load the Whisper model.
    """
    # TODO: Load the Whisper model
    # Hint: use whisper.load_model("base")
    model = whisper.load_model("base")
    return model

# -----------------------------
# TRANSCRIBE AUDIO
# -----------------------------
def transcribe_audio(model, audio_file):
    """
    Transcribe the given audio file.
    """
    # TODO: Use the model to transcribe the audio file
    # Hint: model.transcribe(audio_file)

    result = model.transcribe(audio_file)

    # TODO: Return only the text portion of the result
    transcription = result["text"]

    return transcription

# -----------------------------
# MAIN
# -----------------------------
def main():

    print("Loading Whisper model...")

    try:
        # TODO: Call load_model()
        model = load_model()

    except Exception as e:
        print("ERROR loading model:", e)
        return

    print("Model loaded successfully.")

    try:
        # TODO: Call transcribe_audio()
        transcription = transcribe_audio(model, AUDIO_FILE)

    except FileNotFoundError:
        print(f"ERROR: Could not find {AUDIO_FILE}")
        return

    except Exception as e:
        print("ERROR during transcription:", e)
        return

    print("\n--- TRANSCRIPTION RESULT ---")

    # TODO: Print the transcription result
    print(transcription)

    print("----------------------------")


if __name__ == "__main__":
    main()