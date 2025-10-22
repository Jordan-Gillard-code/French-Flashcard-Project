import random
from tkinter import *
import pandas as pd

BACKGROUND_COLOR = "#B1DDC6"
current_card = {}

try:
    file_to_use_df = pd.read_csv(filepath_or_buffer="data/words_to_learn.csv")
    file_to_use_dict = file_to_use_df.to_dict(orient='records')

except FileNotFoundError:
    file_to_use_df = pd.read_csv(filepath_or_buffer="data/french_words.csv")
    french_words_dict = file_to_use_df.to_dict(orient='records')


#---------------Right or Wrong Functions-------------#
def right():
    print(len(file_to_use_dict))
    if current_card in file_to_use_dict:
        file_to_use_dict.remove(current_card)
    print(len(file_to_use_dict))
    pd.DataFrame(file_to_use_dict).to_csv('data/words_to_learn.csv')

    next_card()

# -----------------Card Functions-------------------#
def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(file_to_use_dict)
    canvas.itemconfig(card_word, text=current_card['French'], fill='black')
    canvas.itemconfig(card_tile, text='French', fill='black')
    canvas.itemconfig(canvas_image, image=card_front_image)
    canvas.config(highlightthickness=0, bg=BACKGROUND_COLOR)
    window.after(3000, func=flip_card)

def flip_card():
    canvas.itemconfig(card_word, text=current_card['English'], fill='white')
    canvas.itemconfig(card_tile, text='English', fill='white')
    canvas.itemconfig(canvas_image, image=card_back_image)
    canvas.config(highlightthickness=0, bg=BACKGROUND_COLOR)

# -------------------Create UI-------------------#
window = Tk()
window.title('Flashy')
window.config(bg=BACKGROUND_COLOR, padx=50, pady=50)

canvas = Canvas(width=800, height=526, highlightthickness=0, bg=BACKGROUND_COLOR)
card_front_image = PhotoImage(file='images/card_front.png')
card_back_image = PhotoImage(file='images/card_back.png')


canvas_image = canvas.create_image(410, 263, image=card_front_image)
canvas.grid(row=0, column=0, columnspan=2)
card_tile = canvas.create_text(400, 150, text='French', font=('Ariel', 40, 'italic'))
card_word = canvas.create_text(400, 263, text='word', font=('Ariel', 60, 'bold'))

wrong_image = PhotoImage(file='images/wrong.png')
wrong_button = Button(image=wrong_image, highlightthickness=0, command=next_card)
wrong_button.grid(row=1,column=0)

right_image = PhotoImage(file='images/right.png')
right_button = Button(image=right_image, highlightthickness=0, command=right)
right_button.grid(row=1,column=1)

flip_timer = window.after(3000, func=flip_card)

next_card()


window.mainloop()
