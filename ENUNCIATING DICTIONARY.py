#use of tkinter module is to create GUI

from tkinter import *

#use of json module is to create words-meanings

import json

#difflib - allow users to compare data sets
#get_close_match - it makes wrong words nearly correct i.e it gets a correct closest match of a wrong spelling
from difflib import get_close_matches

#messagebox - to display messages
from tkinter import messagebox

#pyttsx3 - it converts text to audio
import pyttsx3

# creating instance of engine class
engine =pyttsx3.init()

#Getting the voice
voice = engine.getProperty("voices")

#setting which voice we want (0- male voice, 1- female voice)
engine.setProperty("voice", voice[1].id)

         # --------------------------------------------------------------------------------------------------
          #                                      FUNCTIONALITY PART
           #  -------------------------------------------------------------------------------------------------

def search():

    #opening the word meaning file
    data = json.load(open("data.json"))
    word = entry.get()

    # In json words are in lowercase. So, if we search in uppercase it converts to lower
    word = word.lower()
    if word in data:
        meaning = data[word]
        mean_box.delete(1.0, END)

        # to access only values
        for item in meaning:
            mean_box.insert(END, u'\u273F'+item+ "\n\n")
    elif len(get_close_matches(word, data.keys())) > 0:
        close_match = get_close_matches(word, data.keys())[0]

        #askyesno - helps to display msg box
        res = messagebox.askyesno('Confirm', 'Did you mean ' + close_match + ' instead?')

        if res == True:
            entry.delete(0, END)
            entry.insert(END, close_match)
            meaning = data[close_match]
            mean_box.delete(1.0, END)
            for item in meaning:
                mean_box.insert(END, u'\u273F' + item + "\n\n")
        else:
            messagebox.showerror("ERROR", "The word doesn't exist, kindly recheck it")
            entry.delete(0, END)
            mean_box.delete(1.0, END)
    else:
        messagebox.showinfo("Information", "The word doesn't exist")
        entry.delete(0, END)
        mean_box.delete(1.0, END)

#Performance of clear icon
def clear():
    #it deletes the entire word in search box
    entry.delete(0, END)
    #it deletes the entire word in meaning box
    mean_box.delete(1.0, END)

# Performance of stop icon

def exit():
    res = messagebox.askyesno("CONFIRM", "Do you wanna exit?")

    # if we press Yes
    if res == True:
        window.destroy()

    #if we press No
    else:
        pass

#Making the voice icon to read the content in search box

def wordaudio():
    engine.say(entry.get())
    engine.runAndWait()
#Making the voice icon to read the content in meaning box
def mean_audio():
    engine.say(mean_box.get(1.0, END))
    engine.runAndWait()
""" --------------------------------------------------------------------------------------------------
                                                GUI PART
             -------------------------------------------------------------------------------------------------"""
#Tk() - creating window
window = Tk()

#Geometry - setting size of the window
window.geometry("1000x600+5+5")

#title - setting tite of the window
window.title("ENUNCIATING DICTIONARY")

'''resizable - allows us to resize the window. Here, False is given so that it hides the resizable options i.e., can't 
                                                                                      change the size of the window'''
window.resizable(False, False)

#PhotoImage- Getting the bg of window
img = PhotoImage(file = "dict1 (1) (1).png")

#Label - Applying the bg image
lbl = Label(window, image = img)
lbl.place(x = -2, y = 0) #coordinates to apply the bg image

#Creating text in search box
txt_lbl = Label(window, text = 'ENTER THE WORD THAT YOU WANTS TO KNOW THE MEANING: ', font=("Algerian", 14, "bold"),
                foreground = "violet red", bg = "white")
txt_lbl.place(x = 100, y = 100) #coordinates to apply the text

#creating search box
entry = Entry(window, font = ("Calibri", 30, "bold"), justify = CENTER, bd = 10, relief = RIDGE)
entry.place(x = 150, y =150) #coordinates to apply the entry box

#Getting the search icon
searchimg = PhotoImage(file = "search (3).png")
searchbutton = Button(window, image = searchimg, bd = 0, bg = "white", cursor = "hand2", activebackground = "white",
                      command = search) #applying the search icon
searchbutton.place(x = 200, y = 230) #coordinates to apply the search icon

#Getting the voice icon for searching content
voice = PhotoImage(file = "voice.png")
voicebutton = Button(window, image = voice, bd = 0, bg = "white", cursor = "hand2", activebackground = "white",
                     command = wordaudio) #applying the voice icon for seaching content
voicebutton.place(x = 470, y = 230) #coordinates to apply the voice icon

#Creating text in meaning box
mean_lbl = Label(window, text = 'MEANING: ', font=("Algerian", 14, "bold"), foreground = "purple", bg = "white")
mean_lbl.place(x = 300, y = 300) #coordinates to apply the text

#creating meaning box
mean_box = Text(window, width = 50, height = 9, font = ("Calibri", 10, "bold"), bd = 15, relief = RIDGE)
mean_box.place(x = 150,y = 350)#coordinates to apply meaning box

#Getting voice icom for meaning box
voiceimg = PhotoImage(file = "voice.png")

#Inserting voice button and adding some features to it
voicebutton = Button(window, image = voiceimg, bd = 0, bg = "deep pink", cursor = "hand2", command = mean_audio)
voicebutton.place(x = 320, y = 530) #coordinates of applying voice button

#Getting clear icon
clearimg = PhotoImage(file = "delete0 (1).png")

#inserting clear button and adding some features to it
clearbutton = Button(window, image = clearimg, bd = 0 , bg = "deep pink", cursor = "hand2",command=clear)
clearbutton.place(x = 210, y = 530) #coordinates of applying clear button
exitimg = PhotoImage(file = "sign_stop1.png")

# inserting exit button and adding some features
exitbutton = Button(window, image = exitimg, bd = 0, bg = "deep pink", cursor = "hand2", command= exit)
#coordinates of applying exit button
exitbutton.place(x = 420, y = 530)

#To activate enter key intead of clicking search icon
def enter_key(event):
    searchbutton.invoke()
window.bind("<Return>", enter_key)
window.mainloop()