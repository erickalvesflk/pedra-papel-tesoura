from tkinter import *
from random import choice
import os

window = Tk()

# settings
SIZE = '500x500'
BACKGROUND = '#202020'

pasta_atual = os.path.dirname(os.path.abspath(__file__))

IMAGES = {
    'PAPER': PhotoImage(file= os.path.join(pasta_atual, 'img', 'paper.ico')).subsample(2),
    'ROCK': PhotoImage(file= os.path.join(pasta_atual, 'img', 'pedra.ico')).subsample(2),
    'SCISSORS': PhotoImage(file= os.path.join(pasta_atual, 'img', 'scissors.ico')).subsample(2),
    'LOGO': PhotoImage(file= os.path.join(pasta_atual, 'logo.ico'))
}

window.title("Rock, Paper and Scissors")
window.iconphoto(False,IMAGES['LOGO'])
window.config(bg=BACKGROUND)

BUTTON_CONFIG = lambda text, command : Button(text=text ,command = lambda: command(text.lower()) ,bg='#18E534',fg="white",font=("Fira Code", 15, "bold"),border=None,width= 8, relief="flat")

# player points, bot points
points = [0,0]

# geometry window
window.geometry(SIZE)
window.resizable(False,False)

# system - functions

def transform_answer(answer):
    if answer == 'paper':
        return 1
    
    elif answer == 'rock':
        return 1.1

    elif answer == 'scissors':
        return 2.1

def sys_win(player_answer,bot_answer):

    equation = round(player_answer - bot_answer,2)

    # paper win, rock win, scissors win
    types_win = [-0.1, -1, 1.1]

    for type_win in types_win:

        if equation == type_win:
            return 'PLAYER WIN'
            
        elif equation == type_win * -1:
            return 'BOT WIN'
        
        elif equation == 0:
            return 'EQUALS'

def bot_answer():    

    bot_answer_text = choice(['paper', 'rock', 'scissors'])
    bot_answer = transform_answer(bot_answer_text)

    img_bot_answer.config(image=IMAGES[str.upper(bot_answer_text)])

    return [bot_answer_text, bot_answer]

# gui functions

def clicked_event(option):
    player_answer = transform_answer(option)

    bot_answer_result = bot_answer()

    img_player_answer.config(image=IMAGES[str.upper(option)])
    
    player_output.config(text=f'player: {option}')
    bot_output.config(text=f'bot: {bot_answer_result[0]}')

    win_gui(sys_win(player_answer,bot_answer_result[1]), winner_gui)

def win_gui(winner, gui):
    if winner[0] == 'P':
        gui.config(text = winner)
        points[0] += 1
    elif winner[0] == 'B':
        gui.config(text = winner)
        points[1] += 1
    elif winner[0] == 'E':
        gui.config(text = 'EQUALS OBJECTS!')

    points_gui.config(text = f'player : {points[0]} vs bot : {points[1]}')

# create elements
title = Label(text="Rock, Paper and Scissors",bg=BACKGROUND,fg="white",font=("Arial", 15, "bold"))
isntrutions = Label(text="Select a object:",bg=BACKGROUND,fg="gray",font=("Arial", 15, "bold"))

winner_gui = Label(text="anyone",bg=BACKGROUND,fg="white",font=("Arial", 15, "bold"))
points_gui = Label(text="player : 0 vs bot : 0",bg=BACKGROUND,fg="white",font=("Arial", 12, "bold"))

player_output = Label(text="player : ",bg=BACKGROUND,fg="white",font=("Arial", 10, "bold"))
bot_output = Label(text="bot : ",bg=BACKGROUND,fg="white",font=("Arial", 10, "bold"))

paper = BUTTON_CONFIG('Paper',clicked_event)   
scissors = BUTTON_CONFIG('Scissors',clicked_event)       
rock = BUTTON_CONFIG('Rock',clicked_event)       

img_player_answer = Label(window,image=IMAGES['PAPER'],background=BACKGROUND)
img_bot_answer = Label(window,image=IMAGES['PAPER'],background=BACKGROUND)

#execução
title.place(relx=0.5, rely=0.1, anchor=CENTER)
isntrutions.place(relx=0.5, rely=0.4, anchor=CENTER)

# objects buttons
paper.place(relx=0.2, rely=0.5, anchor=CENTER)
scissors.place(relx=0.5, rely=0.5, anchor=CENTER)
rock.place(relx=0.8, rely=0.5, anchor=CENTER)

# points display
points_gui.place(relx=0.5, rely=0.6, anchor=CENTER)

# object choice photo
img_player_answer.place(relx=0.3, rely=0.65, anchor=E)
img_bot_answer.place(relx=0.7, rely=0.65, anchor=W)

# text answer display
player_output.place(relx=0.3, rely=0.75, anchor=E)
bot_output.place(relx=0.7, rely=0.75, anchor=W)

# text winner display
winner_gui.place(relx=0.5, rely=0.8, anchor=CENTER)

# function
window.mainloop()