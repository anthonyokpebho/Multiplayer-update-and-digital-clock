from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from time import strftime



a=1000
scr=Tk()
scr.geometry("800x700")
scr.config(background="Tan",bd=10,borderwidth=10,relief="ridge")
scr.title("Digital Clock")
L=Label(scr,text="display the time here")

def showtime():
    print(strftime("%H:%M:%S:%p %a %A %d %b %B %m %y %Y %Z "))
    s=strftime("%h:%M:%S %p")
    L.config(text=s)
    L.after(1000,showtime())
Button(scr,text="clock",command=showtime).place(x=300,y=350)

def showcalendar():
    print(strftime("%H:%M:%S:%p %a %A %d %b %B %m %y %Y %Z "))
    c=strftime("%a,%d,%b,%y,%Z")
    L.config(text=c)
Button(scr,text="calendar date",command=showcalendar).place(x=500,y=350)



L.pack(pady=40)
scr.mainloop()
