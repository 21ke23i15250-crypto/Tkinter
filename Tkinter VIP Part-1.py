from tkinter import *
window = Tk()
window.title('Tkinter Sample window')
window.geometry('300x300')

greetings = Label(text = "Hello user" , fg = 'black' , bg = 'White')
button = Button(text = "Click me" , bg = 'black' , fg = 'White')
entry = Entry(fg = "yellow" , bg = "blue" , width = 50)
greetings.pack()
button.pack()
entry.pack()

frame = Frame(master=window, relief=RAISED , borderwidth = 5)
frame.pack()
label = Label(master=frame , text='Sample frame' )
label.pack

textbox = Text(fg = 'green', bg='yellow')
textbox.pack()
window.mainloop()
