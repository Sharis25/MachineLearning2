import pyttsx3 # type: ignore

voz = pyttsx3.init()
voces = voz.getProperty('voices')
voz.setProperty('rate',130)
voz.setProperty('volume',2)
voz.setProperty('voice',voces[0].id)

voz.say("Hola jorge tienes el culo bien rico mamaaasita ni pareciera que tienes sida cachondita")
voz.runAndWait()
