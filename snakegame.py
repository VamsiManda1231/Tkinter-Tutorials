import tkinter
import random


h=700
w=700
space=50

window=tkinter.Tk()
window.resizable(False,False)

snakecol="white"
foodcol="red"
score=0
body=3

class Snake:
    def __init__(self):
        self.bodysize=body
        self.cooedinates=[]
        self.squares=[]

        for i in range(body):
            self.cooedinates.append([0,0])

        for x,y in self.cooedinates:
            self.squares.append(x,y,x+space,y+space,fill=snakecol,tag="snake")
class Food:
    def __init__(self):
        x=random.randint(0,(w/space)-1)*space
        y=x=random.randint(0,(h/space)-1)*space
        self.coordiante=[x,y]
        canva.create_oval(x,y,x+space,y+space,fill=foodcol,tag="food")



scorel=tkinter.Label(window,text=f"Score: {score}",fg="green",font=(30))
scorel.pack(pady=10)

canvas=tkinter.Canvas(window,bg="black",height=h,width=w)
canvas.pack()
window.update()
# window geometry
wh=window.winfo_height()
ww=window.winfo_width()
# screen geometry
sh=window.winfo_screenheight()
sw=window.winfo_screenwidth()

x = int((sw / 2) - (w / 2))
y = int((sh / 2) - (h / 2))

# h+w+xpos+ypos
window.geometry(f"{ww}x{wh}+{x}+{y}")




window.mainloop()