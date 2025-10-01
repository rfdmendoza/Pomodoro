from tkinter import *

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
check_mark = "✓"
progress = ""
reps = 1
count_timer = ""
# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global reps, progress
    reps =1
    progress = ""
    window.after_cancel(count_timer)
    status_txt.config(text= "Timer",fg=GREEN)
    canvas.itemconfig(timer_text, text = "00:00")
    check_txt.config(text=f"{progress}")
# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global  reps, progress
    if reps%2 == 1:
        work_time = WORK_MIN * 60
        status_txt.config(text = "Work")
    elif reps%8 == 0:
        work_time = LONG_BREAK_MIN * 60
        status_txt.config(text = "Break", fg = RED)
    else:
        work_time = SHORT_BREAK_MIN * 60
        status_txt.config(text = "Break", fg = PINK)
    countdown(work_time)
    reps += 1

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def countdown(t):
    global count_timer
    if t >=0:
        mins, secs= divmod(t, 60)
        timer = '{:02d}:{:02d}'.format(mins, secs)
        count_timer = window.after(1000, countdown, t - 1)
        canvas.itemconfig(timer_text, text = timer)
    else:
        if reps%2 == 0:
            add_check()
        start_timer()

def add_check():
    global progress
    progress += check_mark
    check_txt.config(text=f"{progress}")


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro Timer")
window.minsize(width=300, height= 300)
window.config(bg =YELLOW )


status_txt= Label(text = "Timer", fg = GREEN, bg = YELLOW, font = (FONT_NAME, 35, "bold"))
status_txt.grid(column= 1, row = 0)

start_btn = Button(text = "Start", highlightthickness= 0, command=start_timer)
start_btn.grid(row=2,column=0, padx = 15, pady= 5)

reset_btn = Button(text = "Reset",highlightthickness= 0, command= reset_timer)
reset_btn.grid(row=2,column=2, padx = 15, pady= 5)

check_txt = Label(text =f"{progress}", fg = GREEN, bg = YELLOW, font = (FONT_NAME, 10, "bold"))
check_txt.grid(row = 3, column = 1, pady= 20)

canvas = Canvas(width=200, height= 224, bg = YELLOW, highlightthickness= 0)
img = PhotoImage(file="tomato.png")
canvas.create_image(100,112, image = img)
timer_text = canvas.create_text(100,130, text ="00:00", fill = "white", font = (FONT_NAME, 35, "bold"))
canvas.grid(row = 1, column = 1)


window.mainloop()
