import tkinter as tk

# The window
window = tk.Tk()
window.title("Mile to Km Converter")
window.geometry("300x300")
window.config(padx=20, pady=20)

# The entry for the miles
miles_box = tk.Entry()
miles_box.grid(column=1, row=0)
miles_box.config(width=10)
miles_box.insert(tk.END, "0")

# Miles label beside the entry box
miles_label = tk.Label(window, text="Miles")
miles_label.grid(column=2, row=0)

# "Is equal to" label beside the "zero" changing label
equal_label = tk.Label(window, text="Is equal to: ")
equal_label.grid(column=0, row=1)

# Label starting at 0. Changes with user input.
result_label = tk.Label(window, text="0")
result_label.grid(column=1, row=1)

# Km label
km_label = tk.Label(window, text="Km")
km_label.grid(column=2, row=1)

# Calculate button
def button_click_convert():
    miles = float(miles_box.get())
    converted_measure = miles * 1.60934
    result_label.config(text=converted_measure)

calc_button = tk.Button(text="Calculate", command=button_click_convert)
calc_button.grid(column=1, row=2)








window.mainloop()