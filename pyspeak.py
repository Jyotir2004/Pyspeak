import pyttsx3

def audio(voice):
    engine=pyttsx3.init()
    engine.say(voice)
    engine.runAndWait()


audio("i am your Jarvis, how can i help you")


engine=pyttsx3.init()
engine.say("i am your Jyotir, how can i help you")
engine.runAndWait()