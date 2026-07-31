from gtts import gTTS
import uuid


# ==================================
# Text To Speech Engine
# ==================================

def speak_text(text):
    """
    Convert AI feedback/question into voice
    using Google Text To Speech
    """

    try:

        if not text:
            return {
                "success": False,
                "message": "No text provided"
            }


        # Unique audio filename
        filename = f"speech_{uuid.uuid4().hex}.mp3"


        # Generate speech
        tts = gTTS(
            text=text,
            lang="en",
            slow=False
        )


        # Save audio file
        tts.save(filename)


        return {
            "success": True,
            "message": "Speech generated successfully",
            "file": filename
        }


    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }