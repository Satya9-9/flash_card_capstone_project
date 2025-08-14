import random

import pandas as pd
from random import randint
from pandas.core.interchange.dataframe_protocol import DataFrame

BACKGROUND_COLOR = "#B1DDC6"
current_card = {}



#------------Reading data from csv------------------------------------------------
try:
    data = pd.read_csv("data/words to learn.csv")

except FileNotFoundError:
    orignal_data = pd.read_csv("data/french_words.csv")
    dict_record = orignal_data.to_dict(orient="records")
else:
    dict_record = data.to_dict(orient="records")

print(dict_record)

def flip_card():
    canvas.itemconfig(canvas_img,image =card_back_image)
    canvas.itemconfig(card_title, text="English",fill = "white")

    Word =current_card['English']
    canvas.itemconfig(card_word, text=Word,fill = "white")


def next_card():
    # by doing this global we can use the current card value anywhere
    global current_card,flip_timer
    # everytime we go to right or wrong button
    #then we will invalidate the old timer
    flip_timer = window.after_cancel(flip_timer)

    # this is giving a random dictonary element from the list
    current_card = random.choice(dict_record)
    Word = current_card['French']
    canvas.itemconfig(card_title,text = "French",fill = "black")
    canvas.itemconfig(card_word,text = Word,fill = "black")
    canvas.itemconfig(canvas_img,image = card_front_image)
    flip_timer = window.after(3000,flip_card)
    print(current_card)

def is_known():
    if current_card in dict_record:
        dict_record.remove(current_card)
        print(len(dict_record))
        next_card()

        # now we will save the non learned words to csv
        data = pd.DataFrame(dict_record)
        data.to_csv("data/words to learn.csv",index=False)


#-------------------UI SETUP------------------------------------------------------
from tkinter import *

window = Tk()
window.title("Flashy")

window.config(pady=50,padx=50,background=BACKGROUND_COLOR)
# after program is running then timer starts it flip timer record the timer
flip_timer = window.after(3000, flip_card)

card_back_image = PhotoImage(file=r"images\card_back.png")

# creating the flash card with the text on it

canvas = Canvas(width=800,height=526,highlightthickness=0,background=BACKGROUND_COLOR)
card_front_image = PhotoImage(file=r"images\card_front.png")
canvas_img = canvas.create_image(400,263,image = card_front_image)
card_title =canvas.create_text(400,150,font=("Ariel",40,"italic"),text="")
card_word = canvas.create_text(400,263,font=("Ariel",60,"bold"),text="")
canvas.grid(row=0,column=0,columnspan=2)


#right button and left button
right = PhotoImage(file=r"images\right.png")
rightbutton = Button(image=right,
                border=1,background=BACKGROUND_COLOR,command=is_known)
rightbutton.grid(row=1,column=0)

wrong = PhotoImage(file=r"images\wrong.png")
wrongbutton = Button(image=wrong,
                border=1,background=BACKGROUND_COLOR,command=next_card)
wrongbutton.grid(row=1,column=1)


next_card()
window.mainloop()

