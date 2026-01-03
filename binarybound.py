import tkinter as tk
from tkinter import *
import random

# 1. Creating the GUI Window
win = tk.Tk()
win.geometry("750x750")
win.title("Binary Bound Game")

# 2. Initializing Variables and Random Number
num = random.randint(1, 50)
hint = StringVar()
score = IntVar()
final_score = IntVar()
guess = IntVar()

# Setting initial values
hint.set("Guess a number between 1 to 50")
score.set(5)
final_score.set(score.get())

# 3. Execution Function
def fun():
    try:
        x = guess.get()
    except:
        hint.set("Please enter a valid number")
        return

    if score.get() > 0:
        # Check if out of range (1-50)
        if x > 50 or x < 1:
            hint.set("Out of range! You lost 1 chance")
            score.set(score.get() - 1)
        elif num == x:
            hint.set("Congratulations! YOU WON!!!")
            # Score doesn't necessarily need to decrease on a win, 
            # but keeping your logic:
            score.set(score.get() - 1)
        elif num > x:
            hint.set("Your guess was too low: Guess higher")
            score.set(score.get() - 1)
        elif num < x:
            hint.set("Your guess was too high: Guess lower")
            score.set(score.get() - 1)
        
        final_score.set(score.get())
        
        # Check if that was the last chance
        if score.get() == 0 and num != x:
            hint.set("Game Over! You Lost. The number was " + str(num))
    else:
        hint.set("Game Over! Restart to play again.")

# 4. Creating Labels, Entry Boxes and Buttons
Label(win, text='I challenge you to guess the number', font=("Courier", 25)).place(relx=0.5, rely=0.09, anchor=CENTER)

# Entry for user guess
Entry(win, textvariable=guess, width=3, font=('Ubuntu', 50), relief=GROOVE).place(relx=0.5, rely=0.3, anchor=CENTER)

# Button to check answer
Button(win, width=8, text='CHECK', font=('Courier', 25), command=fun, relief=GROOVE, bg='light blue').place(relx=0.5, rely=0.5, anchor=CENTER)

# Entry/Label for hints
Entry(win, textvariable=hint, width=50, font=('Courier', 15), relief=GROOVE, bg='orange', justify=CENTER).place(relx=0.5, rely=0.7, anchor=CENTER)

# Labels for scoring
Label(win, text='Score out of 5', font=("Courier", 25)).place(relx=0.3, rely=0.85, anchor=CENTER)
Entry(win, textvariable=final_score, width=2, font=('Ubuntu', 24), relief=GROOVE).place(relx=0.61, rely=0.85, anchor=CENTER)

win.mainloop()