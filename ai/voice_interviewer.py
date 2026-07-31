from gtts import gTTS
import uuid
import os


# ==================================
# Text To Speech Helper
# ==================================

def generate_voice(text):
    """
    Convert text into speech audio file
    """

    try:
        if not text:
            return None


        filename = f"voice_{uuid.uuid4().hex}.mp3"


        tts = gTTS(
            text=text,
            lang="en",
            slow=False
        )


        tts.save(filename)


        return filename


    except Exception as e:
        print("TTS Error:", e)
        return None



# ==================================
# AI Interviewer Voice
# ==================================

def speak_question(question):
    """
    AI interviewer speaks question
    """

    return generate_voice(question)



# ==================================
# AI Feedback Voice
# ==================================

def speak_feedback(feedback):
    """
    AI feedback voice
    """

    return generate_voice(feedback)