import tkinter
from tkinter import PhotoImage

root=tkinter.Tk()
root.title("My App")





img_path=PhotoImage(file=r"C:\Users\DELL\Downloads\tkinter\img.png")
bg=tkinter.Label(root,image=img_path)
bg.place(relheight=1,relwidth=1)

text=tkinter.Label(root,text="Welcome!")
text.pack()

root.mainloop()