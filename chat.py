import tkinter
from tkinter import *
from tkinter import scrolledtext

root=tkinter.Tk()
root.geometry("400x600")
root.title("Chat Box")

def sendtext():
    input=userchat.get("1.0",END)
    chatpanel.config(state=NORMAL)
    chatpanel.insert(END,"you: "+input,'user')
    chatpanel.insert(END,"Bot: "+"Iam fine thankyou"+"\n")
    chatpanel.config(state=DISABLED)
    userchat.delete("1.0",END)

head=tkinter.Label(root,text="My chat App",bg="green",fg="white",height=3,font=("Georgia",20))
head.pack(fill=X,expand=True)

chatpanel=scrolledtext.ScrolledText(root,height=19,bg='black',fg='white',state=DISABLED)
chatpanel.pack(pady=10)
chatpanel.tag_config('user',foreground='yellow')



userchat=scrolledtext.ScrolledText(root,height=10,bg='white')
userchat.pack(pady=10)

submit=tkinter.Button(root,text="Ask",command=sendtext)
submit.pack(pady=10)

root.mainloop()