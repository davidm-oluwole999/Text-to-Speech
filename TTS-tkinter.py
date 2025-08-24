from tkinter import *
import os
from gtts import gTTS
from tkinter.filedialog import asksaveasfile

root=Tk()
root.geometry('400x400')
root.title('Text to Speech')
root.config(bg='darkslategrey')

def text2s():
    text=tts.get()
    speech=gTTS(text, lang= 'en')
    speech.save("speech.mp3")
    os.system('speech.mp3')

Label(root, text='Enter the text you would like to convert to speech.').pack(pady=10)
tts=Entry(root, width= 80)
tts.pack(pady= 15)
Button(root, text= 'Generate Speech', command= text2s).pack(pady= 20)

root.mainloop()