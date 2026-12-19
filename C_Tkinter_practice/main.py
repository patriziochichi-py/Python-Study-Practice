import tkinter

window = tkinter.Tk()
window.title("My first GUI program!")
window.minsize(width=500, height=300)
window.config(padx=20, pady=20)

# label
my_label = tkinter.Label(text="I'm a label", font=("Arial", 24, "bold"))
my_label.grid(row=0, column=0)
# my_label["text"] = "New Text"
# my_label.config(text="New Text")

#Button!
def button_clicked():
    my_label.config(text= input.get())
    print("clicked")
button = tkinter.Button(text= "Click me!", command=button_clicked)
button.grid(row=1, column=1)

#New button
def button2_clicked():
    pass
button2 = tkinter.Button(text="Click me!", command=button2_clicked)
button2.grid(row=0, column=2)

# Entry
input = tkinter.Entry(width=10)
input.get()
input.grid(row=2, column=3)

window.mainloop()