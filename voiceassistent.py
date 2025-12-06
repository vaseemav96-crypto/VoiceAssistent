#voice assistent
from gtts import gTTS#google text to speech
import speech_recognition as sr#speech recognization
import playsound#background voice
from time import ctime#present time
import os#extract os
import re#txt manipulate
import uuid#universal unique id
import smtplib#transfer mails
import webbrowser#map
#to make sure it listens
def listen():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Start talking")
        audio = r.listen(source,phrase_time_limit=5)
    data = ""
    #exception handling
    try:
        data=r.recognize_google(audio,language='en-US')
        print("You said:"+data)
    except sr.UnknownValueError:
        print("I cannot hear you")
    except sr.RequestError as e:
        print("Request Failed")
    return data
listen()
#to respond back with audio
def respond(String):
    print(String)
    tts=gTTS(text = String,lang = 'en-US')
    tts.save("speech.mp3")
    filename = "Speech%s.mp3"%str(uuid.uuid4())
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)

def virtual_assistant(data):
    """give your actions"""
    if "how are you" in data:
        listening = True
        respond("Good and doing well")
    if "time" in data:
        listening =True
        respond(ctime())
    if "open google" in data.casefold():
        listening =True
        url = "https://www.google.com/"
        webbrowser.open(url)
        respond("Success")
    if "locate" in data:
        webbrowser.open('https://www.google.com/maps/search/'+data.replace("locate",""))
        result="Located"
        respond("Located {}".format(data.replace("locate","")))
    if "email" in data:
        listening = True
        respond("Whom should i send email to?")
        to = listen().lower()
        edict = {'sweety':'vaseemav96@gmail.com'}
        toaddr= edict[to]
        respond("What is the subject?")
        subject =listen()
        respond("What should i tell that person?")
        message =listen()
        content ='Subject :{}\n\n{}'.format(subject,message)
        #init gmail SMTP
        mail=smtplib.SMTP('smtp.gmail.com',587)
        #identify the server
        mail.ehlo()
        mail.starttls()
        #login
        mail.login('vaseemav96@gmail.com','wjtv rych rwiq mqal')
        mail.sendmail('vaseemav96@gmailcom',toaddr,content)
        mail.close()
        respond('Email sent')
    if "stop" in data:
        listening =False
        print("Listening stopped")
        respond("Okay done take care.....")
        try:
            return listening
        except UnboundLocalError:
            print("Timedout")

respond("Hey seema how are you")
listening =True
while listening == True:
    data = listen()
    listening = virtual_assistant(data)

