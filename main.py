from tkinter import *
import random

window = Tk()
window.geometry("400x250")
window.config(background="white")
window.title("Rock, Paper, Scissors")

computer_options = {
    "0": "Rock",
    "1": "Paper",
    "2": "Scissor"
}

def button_disable():
    rock["state"] = "disable"
    paper["state"] = "disable"
    scissor["state"] = "disable"

def rock():
    computer_choice = computer_options[str(random.randint(0, 2))]
    if computer_choice == "Rock":
        result = "Rock   VS   Rock\nIt's a draw!"
    elif computer_choice == "Paper":
        result = "Rock   VS   Paper\nComputer wins!"
    else:
        result = "Rock   VS   Scissor\nPlayer wins!"
    result_label.config(text=result)
    button_disable()

def paper():
    computer_choice = computer_options[str(random.randint(0, 2))]
    if computer_choice == "Rock":
        result = "Paper   VS   Rock\nPlayer wins!"
    elif computer_choice == "Paper":
        result = "Paper   VS   Paper\nIt's a draw!"
    else:
        result = "Paper   VS   Scissor\nComputer wins!"
    result_label.config(text=result)
    button_disable()

def scissor():
    computer_choice = computer_options[str(random.randint(0, 2))]
    if computer_choice == "Rock":
        result = "Scissor   VS   Rock\nComputer wins!"
    elif computer_choice == "Paper":
        result = "Scissor   VS   Paper\nPlayer wins!"
    else:
        result = "Scissor   VS   Scissor\nIt's a draw!"
    result_label.config(text=result)
    button_disable()

def play_again():
    result_label.config(text="Player   VS   Computer\n")
    rock["state"] = "active"
    paper["state"] = "active"
    scissor["state"] = "active"

title = Label(window, text="Rock Paper Scissors", fg="dark blue", font='Helvetica 18 bold', bg='white')
title.pack(pady=5)

result_label = Label(window, text="Player   VS   Computer\n", bg='white')
result_label.pack()

frame1 = Frame(window)
frame1.config(background="dark blue")
frame1.pack(pady=5)

rock_button= Button(frame1, bg="dark blue", text="Rock", command=rock, fg='black', width=6)
rock_button.pack(pady=5, padx=40)

paper_button= Button(frame1, bg="dark blue", text="Paper", command=paper, fg='black', width=6)
paper_button.pack(pady=5)

scissor_button= Button(frame1, bg="dark blue", text="Scissors", command=scissor, fg='black', width=6)
scissor_button.pack(pady=5)

retry = Button(window, fg="black", bg="white", text="Play again?", command=play_again)
retry.pack(pady=10, padx=20)

frame1.mainloop()
window.mainloop()