import pyttsx3
import threading


# ==================================
# Text To Speech Engine
# ==================================

def speak_text(text):

    """
    Convert AI feedback/question into voice
    """

    try:

        def run_speech():

            engine = pyttsx3.init()


            # Speaking Speed

            engine.setProperty(
                "rate",
                150
            )


            # Volume

            engine.setProperty(
                "volume",
                1.0
            )


            # Select Voice

            voices = engine.getProperty(
                "voices"
            )


            if len(voices) > 0:

                engine.setProperty(
                    "voice",
                    voices[0].id
                )


            engine.say(
                text
            )


            engine.runAndWait()



        # Run separately (Streamlit friendly)

        thread = threading.Thread(
            target=run_speech
        )

        thread.start()


        return {
            "success": True,
            "message": "Speech started"
        }



    except Exception as e:


        return {
            "success": False,
            "message": str(e)
        }