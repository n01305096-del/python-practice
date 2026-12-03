from tkinter import *

def click():
    label['width'] = 15
    label['text'] = 'Інформатика'
    label['fg'] = 'blue'
    label['bg'] = 'yellow'

root = Tk()
root.geometry('300x250')

label = Label()
label.pack(pady=10)

button = Button(text='Click', command=click)
button.pack()

root.mainloop()
