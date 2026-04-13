import tkinter
import openpyxl
from tkinter import messagebox
from openpyxl import load_workbook

file=r"C:\Users\DELL\Downloads\tkinter\SampleData.xlsx"
a=openpyxl.load_workbook(file)
b=a["SampleData"]

def entry():
    fn=firstnamei.get()
    sn=secondnamei.get()
    ph=phonei.get()

    if fn and sn and ph:
        b.append([fn,sn,ph])
        a.save(file)
    else:
        messagebox.showwarning("Enter all details")

root=tkinter.Tk()
root.geometry("400x400")
root.configure(bg="#EFD9AB")
root.title("Data Sample")

firstnamel=tkinter.Label(root,text="Enter your name")
firstnamel.pack()

firstnamei=tkinter.Entry(root)
firstnamei.pack()

secondname1=tkinter.Label(root,text="Enter your second name")
secondname1.pack()

secondnamei=tkinter.Entry(root)
secondnamei.pack()

phonel=tkinter.Label(root,text="Enter your phone")
phonel.pack()

phonei=tkinter.Entry(root)
phonei.pack()

submit=tkinter.Button(root,text="Submit",command=entry)
submit.pack()
root.mainloop()
