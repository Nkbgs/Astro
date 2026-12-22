import speech_recognition as sr

recognizer = sr.Recognizer()
microphone = sr.Microphone()

def listen():

    with microphone as source:
        try:
            recognizer.adjust_for_ambient_noise(source, duration=1)

            audio = recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=10
                    )
            text = recognizer.recognize_google(audio)

        except sr.WaitTimeoutError:
            return {
                    "success" : False,
                    "text" : "I didn't hear anything."
                }
        
        except sr.UnknownValueError:
            return {
                "success" : False,
                "text" : "Sorry, I couldn't understand that."
            }

        except sr.RequestError:
            return {
                "success" : False,
                "text" : "I'm having trouble connecting to the speech service."
            }

    return {
        "success" : True,
        "text" : text
    }