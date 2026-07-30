import pyttsx3


# Text To Speech Engine

engine = pyttsx3.init()


def speak_question(question):

    """
    AI interviewer speaks question
    """

    engine.say(
        question
    )

    engine.runAndWait()



def speak_feedback(feedback):

    """
    AI feedback voice
    """

    engine.say(
        feedback
    )

    engine.runAndWait()