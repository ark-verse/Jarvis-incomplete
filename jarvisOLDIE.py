import operator
from bs4 import BeautifulSoup
import pyttsx3
import scipy as sp
import speech_recognition
import datetime
import wikipedia
import webbrowser
import os
import smtplib
import pyjokes
from requests import get
import random 
import pyautogui
import pywhatkit as kit
import smtplib
import ctypes
import time
import instaloader
import requests 
import PyPDF2
from pywikihow import search_wikihow
import speedtest
# twillo rec. code RP45B2ATV5NK1XU278UC4QLM  phno. +18652235037

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

# text to speech
def speak(audio):
    engine.say(audio)
    print(audio)
    engine.runAndWait()
# speech to text
def takeCommand():
    r = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as source:
        print("Listening to ARK.....")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source,0,4)

    try:
        print("Understanding..")
        query  = r.recognize_google(audio,language='en-in')
        print(f"You Said: {query}\n")
    except Exception as e:
        print("SirSay that again")
        return "None"
    query = query.lower()
    return query
#send  text
# to send emails
def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('aaditya260208gmail.com', 'devack47')
    server.sendmail('aaditya260208gmail.com', to, content)
    server.close()
    
# to search on Google
def google_search(query):
    # ... (implementation of the Google search function)
    return

def activate_and_search():
    speak("Google mode activated. What would you like to search for?")
    query = takeCommand()

    if query:
        search_result = google_search(query)
        speak(search_result)
        print(search_result) 
    else:
        speak("Error 444")
    
# Calculator
def calculate(expression):
    try:
        # Convert the expression to a SymPy expression
        sympy_expr = sp.sympify(expression)

        # Evaluate the expression
        result = sp.N(sympy_expr)  # Evaluate numerically

        return f"The result is: {result}"
    except (sp.SympifyError, ValueError) as e:
        return f"Error: Invalid expression. {e}"



def wish():
    hour = int(datetime.datetime.now().hour)  # Get current hour (0-23)

    # Intended line with a typo (fixed):
    tt = time.strftime("%I:%M:%p")  # Format time as 12-hour format (HH:MM AM/PM)

    if hour >= 0 and hour < 12:
        speak(f"Good Morning!, its {tt}")
    elif hour >= 12 and hour < 18:
        speak(f"Good Afternoon!, its {tt}")
    else:
        speak(f"Good Evening!, its {tt}")

    speak("I am Jarvis. Please tell me how may I help you")
    
# to read pdf
def pdf_reader():
    book = open('python.pdf', 'rb')
    pdfReader = PyPDF2.PdfFileReader(book)
    pages = pdfReader.numPages
    speak("total number of pages in this book {pages}")
    speak("sir please enter the page number you want me to read")
    pg = int(input("please enter the page number: "))
    page = pdfReader.getPage(pg)
    text = page.extractText()
    speak(text)

# main function
if __name__ == "__main__":
        speak("Hello A R K")
        wish() 
        query = takeCommand()
        if query:
            # Process the user's command here
            print(f"You said: {query}")

        
        while True:
        
                
            query = takeCommand().lower()
            
            #logic building for tasks
    # #For Web Browsing 
    #         if 'google mode' in query:
    #             activate_and_search()
    #             break
    #For Different OS apps
            if "calculate" in query:
                expression = query.split("calculate")[-1].strip()
                result = calculate(expression)
                speak(result)
                print(result)  # Print result for logging/debugging
    # Extra Features
            if 'joke' in query:
                speak(pyjokes.get_joke())
            if 'time' in query:
                strTime = datetime.datetime.now().strftime("%H:%M:%S")
                speak(f"Sir, the time is {strTime}")
            elif 'ip address' in query:
                ip = get('https://api.ipify.org').text
                speak(f"your IP address is {ip}") 
            elif 'play a r k' in query:
                kit.playonyt("Breaking Boundaries Featuring ARK")
            elif "screenshot" in query:
                speak("sir, please tell me the name of this screenshot file")
                name = takeCommand().lower()
                speak("please sir hold the screen for few seconds, i am taking screenshot")
                time.sleep(3)
                img = pyautogui.screenshot()
                img.save(f"{name}.jpg")
                speak("i am done sir, the screenshot is saved in main folder")
            elif "pdf" in query:
                pdf_reader()
            elif "temperature" in query:
                search = "temperature in my local"
                url = f"https://www.google.com/search?q={search}"
                r = requests.get(url)
                data = BeautifulSoup(r.text, "html.parser")
                temp = data.find("div", class_ = "BNeawe").text
                speak(f"current {search} is {temp}")
            elif "how to do mod" in query:
                # from pywikihow import search_wikihow
                speak("How to do mode Activated")
                while True:
                    speak("Tell me sir, what you wanna do")
                    how = takeCommand()
                    try:
                        if "exit" in how or "quit" in how:
                            speak("How to do mode is deactivated")
                            break
                        else:
                            max_results = 1
                            how_to = search_wikihow(how, max_results)
                            assert len(how_to) == 1
                            how_to[0].print()
                            speak(how_to[0].summary)
                    except Exception as e:
                        speak("Sorry. I am not able to find this")
            
    # basic Conversation
            elif "hello" in query:
                        speak("Hello sir, how are you ?")
            elif "i am fine" in query:
                        speak("that's great, sir")
            elif "how are you" in query:
                        speak("Perfect, sir")
            elif "thank you" in query:
                        speak("you are welcome, sir")
            elif "tired" in query:
                        speak("Playing your favourite songs, sir")
                        a = (1,2,3)
                        b = random.choice(a)
                        if b==1:
                            webbrowser.open("https://youtu.be/v5YuChp90ug?si=RT8FKn94z5P4wP8v")
            elif "your creator" in query:
                        speak("My creator is A R K who is a certified green hat hacker and a programmer also he had more other titles but i like to call him sir A R K")
            elif "your name" or "you" in query:
                        speak("My name is Jarvis")
            elif "introduce" in query:
                        speak("Hi it's Jarvis an Artificial Intelligence Model but i like to call myself A R K's Intelligence, by the way I am genrated just to make something unique and also to learn new developments by A R K")
    #------------------------For Location...........

            elif "location" in query:
                speak("Wait sir, let me check")
                try:
                    ipAdd = requests.get('https://api.ipify.org').text
                    print(ipAdd)  # This line prints the IP address for debugging

                    url = 'https://get.geojs.io/v1/ip/geo/' + ipAdd + '.json'
                    geo_req = requests.get(url)
                    geo_data = geo_req.json()  # Assign the fetched JSON data to geo_data

                    city = geo_data['city']
                    country = geo_data['country']

                    speak(f"Sir i am not sure, but i think we are near to {city} city of {country}")
                except Exception as e:
                    speak("Sorry sir, due to network issue i am not able to find where we are.")
                pass
    # ------------------------------------iNSTRAGRAM pROFILE cHECK
            elif "instagram profile" in query:
                speak("sir please enter the username correctly")
                name = input("Enter username here: ")

                webbrowser.open(f"www.instagram.com/{name}")
                speak(f"Sir here is the profile of the user {name}")
                time.sleep(5)
                speak("sir would you like to download profile picture of the user")
                condition = takeCommand().lower()
                if "yes" in condition:
                    mod = instaloader.Instaloader()
                    mod.download_profile(name, profile_pic_only=True)
                    speak("i am done sir, profile picture is saved in our main folder. have a nice day")
                else:
                    pass
        
    #  System Power    
            elif "shut down the system" in query:
                        speak("Ok sir ,System is shutting Down")
                        os.system("shutdown /s /t 5")
            elif "restart the system" in query:
                        speak("Ok sir ,System is restarting")
                        os.system("shutdown /r /t 5")
            elif "sleep the system" in query:
                        speak("Ok sir ,System is hibernating")
                        os.system("shutdown /h /t 5")  
            elif "lock the system" in query:
                        speak("Ok sir ,System is locked")
                        ctypes.windll.user32.LockWorkStation()
