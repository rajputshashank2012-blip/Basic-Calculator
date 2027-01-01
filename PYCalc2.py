import tkinter as tk
from tkinter import messagebox
app = tk.Tk()
app.geometry('400x350')
app.config(bg='black')
app.title("Calculator")
app.resizable(height=False,width=False)
#Functions
def enable_screen():
    display.config(state='normal')

def disable_screen():
    display.config(state='disabled')

def answer():
    enable_screen()
    display.delete('1.0',tk.END)
    disable_screen()
    try :
        message = float(eval(user.get()))
        enable_screen()
        display.insert('1.0', message)
        disable_screen()
    except :
        messagebox.showerror("ERROR!","Please Try Again")

def clear():
    enable_screen()
    display.delete('1.0',tk.END)
    disable_screen()
    user.delete(0,tk.END)

#Main-Body
label = tk.Label(app,font=('Arial',18),text="PYCALC",bg='black',fg='green')
label.pack(padx=5,pady=5)

display = tk.Text(app,font=('Arial',24),height=4,width=12,fg='green',bg='black')
display.pack(padx=5,pady=5)
disable_screen()

user = tk.Entry(app,font=('Arial',18),fg='green',bg='black')
user.pack(padx=5,pady=5)

ans_btn = tk.Button(app,font=('Arial',16),text='=',bg='black',fg='green',command=answer)
ans_btn.pack(padx=5,pady=5,side='left')

clear_btn = tk.Button(app,font=('Arial',18),text='CLEAR',fg="green",bg='black',command=clear)
clear_btn.pack(padx=5,pady=5,side='left')
app.mainloop()