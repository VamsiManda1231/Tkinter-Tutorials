import tkinter
import openpyxl
from openpyxl import load_workbook
from tkinter import messagebox

file=r"C:\Users\DELL\Downloads\tkinter\Employee.xlsx"
a=openpyxl.load_workbook(file)
b=a["Employee"]

def enterdata():
    name=enamei.get()
    id=eidi.get()
    ph=phonei.get()
    city=cityi.get()
    email=emaili.get()
    exp=expi.get()

    if name and id and ph and city and email and exp:
        b.append([name,id,email,ph,exp,city])
        a.save(file)
    else:
        messagebox.showwarning("Warning", "Fill all the fields")

root=tkinter.Tk()
root.title("Employee Data")
root.geometry("700x700")

enamel=tkinter.Label(root,text="Enter your firstname")
enamel.pack()
enamei=tkinter.Entry(root)
enamei.pack()

eidl=tkinter.Label(root,text="Enter your id")
eidl.pack()
eidi=tkinter.Entry(root,text="Enter your id")
eidi.pack()

emaill=tkinter.Label(root,text="Enter your email")
emaill.pack()
emaili=tkinter.Entry(root)
emaili.pack()

phonel=tkinter.Label(root,text="Enter your phone number")
phonel.pack()
phonei=tkinter.Entry(root)
phonei.pack()

expl=tkinter.Label(root,text="Enter your experience")
expl.pack()
expi=tkinter.Entry(root)
expi.pack()

cityl=tkinter.Label(root,text="Enter your city")
cityl.pack()
cityi=tkinter.Entry(root)
cityi.pack()

submit=tkinter.Button(root,text="Submit",command=enterdata)
submit.pack()

root.mainloop()