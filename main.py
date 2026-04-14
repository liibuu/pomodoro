import math
from tkinter import *
import random
import data

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 5
SHORT_BREAK_MIN = 1
LONG_BREAK_MIN = 5
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global reps
    if timer is not None:
        window.after_cancel(timer)
        timer_label.config(text="Start ugly, finish strong!", fg=GREEN)
        tick_label.config(text="")
        canvas.itemconfig(time_text, text="00:00")
        reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps
    reps += 1

    if reps % 8 == 0:
        timer_label.config(text="Human mode: ON. Grab yourself some coffee.", fg=GREEN)
        count_down(LONG_BREAK_MIN)
    elif reps % 2 == 0:
        timer_label.config(text="Recharge. Next round is coming ...", fg=PINK)
        count_down(SHORT_BREAK_MIN)
    else:
        # text = random.choice(data.working_slogan)
        text = 'Silence the noise. Do the thing!'
        timer_label.config(text=text, fg=RED)
        count_down(WORK_MIN)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    global timer

    count_mins = math.floor(count / 60)
    count_secs = count % 60
    count_time = f"{count_mins:02d}:{count_secs:02d}"
    canvas.itemconfig(time_text, text=count_time)
    if count > 0:
        timer = window.after(1000, count_down, count-1)
    else:
        no_ticks = math.floor(reps / 2)
        tick_label.config(text=no_ticks*"✔")
        start_timer()

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=50, pady=50, bg=YELLOW)

timer_label = Label(window)
timer_label.config(text="Start ugly, finish strong!", font=(FONT_NAME, 42, "bold"), bg=YELLOW, fg=GREEN)
timer_label.grid(row=1, column=2)

tick_label = Label(window)
tick_label.config(text="", font=(FONT_NAME, 14, "bold"), bg=YELLOW, fg=GREEN)
tick_label.grid(row=4, column=2)

start_button = Button(window)
start_button.config(text="Start", font=(FONT_NAME, 14, "bold"), bg=PINK, fg=RED, command=start_timer)
start_button.grid(row=3, column=1)

reset_button = Button(window)
reset_button.config(text="Reset", font=(FONT_NAME, 14, "bold"), bg=PINK, fg=RED, command=reset_timer)
reset_button.grid(row=3, column=3)

canvas = Canvas(width=202, height=224, bg=YELLOW, highlightthickness=False)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato_img)
time_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(row=2, column=2)

window.mainloop()