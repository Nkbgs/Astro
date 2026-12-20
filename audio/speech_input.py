import speech_recognition as sr

recognizer = sr.Recognizer()
microphone = sr.Microphone()

def listen():

    with microphone as source:
        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=10
        )

    try:
        text = recognizer.recognize_google(audio)

    except Exception as e:
        return {
            "success" : False,
            "text" : str(e)
        }

    return {
        "success" : True,
        "text" : text
    }