from tkinter import *
import tkinter as tk
from tkinter.filedialog import *
GUI = Tk()
GUI.config(background = "pink")
GUI.title("Practice")
GUI.geometry("900x700")
def AddItem():
    item=colourentry.get()
    if item!="":
        listbox.insert(END,item)

def DeleteItem():
    index=listbox.curselection()
    listbox.delete(index)

def BgChange(event=None):
    index=listbox.curselection()
    clr=listbox.get(index)
    GUI.config(background = clr)

add = tk.Button(GUI,text="ADD",highlightbackground="pink3",fg="LightPink4",font=("times",25,"bold"),command=AddItem)
add.place(x=400, y=200)

delete = tk.Button(GUI,text="DELETE",highlightbackground="pink3",fg="LightPink4",font=("times",25,"bold"),command = DeleteItem)
delete.place(x=700, y=350)

colourentry = Entry(bg="pink3")
colourentry.place(x=360, y=130)

frame = Frame(GUI)
scrollbar = Scrollbar(frame, orient = "vertical")
scrollbar.pack(side = RIGHT, fill = Y)
listbox = Listbox(frame,width = 50, yscrollcommand=scrollbar.set, bg = 'grey')
listbox.bind("<<ListboxSelect>>",BgChange)

listbox.pack(side = LEFT, padx = 5)
scrollbar.config(command=listbox.yview)
frame.place(x=175, y=300)

GUI.mainloop()
