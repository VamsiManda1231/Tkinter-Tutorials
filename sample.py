import tkinter
from tkinter import messagebox
root=tkinter.Tk() #take base window for Tk


root.geometry("400x400") #mention the default width and height
root.title("sample") #set the title
root.configure(bg="#ADDFFF") 


#function to read input data from input var on submit
def onclick_submit():
    name=snamei.get()
    id=sregi.get()

    if name and id:
        messagebox.showinfo("Captured data")
    else:
        messagebox.showwarning("fill all the fields!")

snamel=tkinter.Label(root,text="Enter your name:") #set the label for any input
snamel.pack(padx=50,anchor=tkinter.W)

snamei=tkinter.Entry(root)
snamei.pack(padx=50,pady=10,anchor=tkinter.W) #pack will be used to add this element into window

sregl=tkinter.Label(root,text="Enter your reg_num:")
sregl.pack(padx=50, anchor=tkinter.W) #padx,y will be used to add space around the content, anchor is used to place content in NSEW


sregi=tkinter.Entry(root)
sregi.pack(padx=50,pady=10,anchor=tkinter.W)

button=tkinter.Button(root,text="Submit",command=onclick_submit)
button.pack()
root.mainloop()