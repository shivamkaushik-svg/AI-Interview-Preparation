import speech_recognition as sr


def convert_speech_to_text(language="en-IN"):

    """
    Convert voice into text
    """

    recognizer = sr.Recognizer()


    try:

        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )


            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=30
            )


        print("Converting...")


        text = recognizer.recognize_google(
            audio,
            language=language
        )


        return {

            "success": True,

            "text": text,

            "message": "Voice converted successfully"

        }



    except sr.WaitTimeoutError:


        return {

            "success": False,

            "text": "",

            "message": "No voice detected"

        }



    except sr.UnknownValueError:


        return {

            "success": False,

            "text": "",

            "message": "Could not understand audio"

        }



    except Exception as e:


        return {

            "success": False,

            "text": "",

            "message": str(e)

        }