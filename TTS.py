import os
from gtts import gTTS
text= input("Enter something to convert into speech:")
speech=gTTS(text, lang= 'en')
speech.save("speech.mp3")
os.system('speech.mp3')