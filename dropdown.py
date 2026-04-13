import tkinter
from tkinter import messagebox, ttk, scrolledtext

root=tkinter.Tk()
root.geometry("400x400")


choice=["CE","ME","IT"]
dropl=tkinter.Label(root,text="Enter the branch")
dropl.pack()
drop=ttk.Combobox(root,values=choice)
drop.pack()


agree=tkinter.IntVar() #unckeck=0 check=1
check=ttk.Checkbutton(root,text="Agree with terms & conditions",variable=agree)
check.pack()

scroll1=scrolledtext.ScrolledText(root,wrap=tkinter.WORD,height=5,state=tkinter.DISABLED,bg='grey')
scroll1.pack()

scroll2=scrolledtext.ScrolledText(root,wrap=tkinter.WORD,height=5)
scroll2.pack(pady=10)

root.mainloop()