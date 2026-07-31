import speech_recognition as sr


# ==================================
# Speech To Text Engine
# ==================================

def convert_speech_to_text(audio_file, language="en-IN"):
    """
    Convert uploaded/recorded audio into text
    Render compatible (No PyAudio required)
    """

    recognizer = sr.Recognizer()

    try:

        # Read audio file
        with sr.AudioFile(audio_file) as source:

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )

            audio = recognizer.record(source)


        # Convert speech to text
        text = recognizer.recognize_google(
            audio,
            language=language
        )


        return {
            "success": True,
            "text": text,
            "message": "Voice converted successfully"
        }


    except sr.UnknownValueError:

        return {
            "success": False,
            "text": "",
            "message": "Could not understand audio"
        }


    except sr.RequestError as e:

        return {
            "success": False,
            "text": "",
            "message": f"Speech service error: {e}"
        }


    except Exception as e:

        return {
            "success": False,
            "text": "",
            "message": str(e)
        }