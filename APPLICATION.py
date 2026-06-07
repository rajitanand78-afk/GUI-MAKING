from tkinter import *
from datetime import date
w=Tk()
w.title("WELCOME TO THE APPLICATION")
w.geometry("400x400")
txt=Text(height=3)
lbl=Label(text='WELCOME WRITE YOUR NAME',width=300,height=1,fg="white",bg="black")
name=Entry()
def display():
    n=name.get()
    message="WELCOME TO MY APPLICATION \nTODAYS DATE IS "+str(date.today())
    m1="HELLO "+n+"\n"
    txt.insert(END,m1)
    txt.insert(END,message)
bnt=Button(text="procced",command=display,fg="white",bg='black')
lbl.pack()
name.pack()
bnt.pack()
txt.pack()
w.mainloop()