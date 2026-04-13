import tkinter
from tkinter import *
from tkinter import scrolledtext

root = tkinter.Tk()
root.geometry("400x700")

greet = ["hello","hi","howdy","namaste","vanakkam"]

def response():
    userinput = usertext.get("1.0", END).strip().lower()

    if userinput == "":
        return

    bottext.config(state=NORMAL)

    if any(x in userinput for x in greet):
        bottext.insert(END, "Bot: Hi! How can I help you\n")
    else:
        bottext.insert(END, "Bot: Sorry I cant understand, Can you specify more clearly?\n")

    bottext.config(state=DISABLED)

    usertext.delete("1.0", END)

    bottext.see(END)


head = tkinter.Label(root, text="MY CHATBOT", bg="blue", fg="white", font=("Georgia", 23))
head.pack(expand=True, fill=BOTH)

bottext = scrolledtext.ScrolledText(root, bg="black", fg="white", state=DISABLED)
bottext.pack(expand=True, fill=BOTH, pady=10)

usertext = scrolledtext.ScrolledText(root, bg="white", height=5, font=("Georgia"))
usertext.pack(expand=True, fill=BOTH, pady=10)

submit = tkinter.Button(root, text="Submit", command=response)
submit.pack(pady=10)

root.mainloop()