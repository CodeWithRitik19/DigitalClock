import tkinter as tk
from time import strftime

root = tk.Tk()
root.title("ritiks digital clock")



def time():
    string = strftime(" %H:%M:%S %p \n %D")
    label.config(text=string)
    label.after(1000,time)
    
    
label = tk.Label(root ,font=("calibri",55,"bold"),background="black",foreground="blue")
label.pack(anchor="center")

time()
root.mainloop()