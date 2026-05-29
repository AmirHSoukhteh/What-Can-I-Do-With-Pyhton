from tkinter import *

def miles_to_kilometer():
    try:
        mile = user_input.get()
        km = float(mile) * 1.60934
        kilometer_result_label.config(text=f"{round(km, 2)}")
        miles_label.config(text="Miles")
        kilometer_label.config(text="Km")
    except ValueError:
        kilometer_result_label.config(text="Invalid input")

def kilometer_to_miles():
    try:
        km = user_input.get()
        mile = float(km) / 1.60934
        kilometer_result_label.config(text=f"{round(mile, 2)}")
        miles_label.config(text="Km")
        kilometer_label.config(text="Miles")
    except ValueError:
        kilometer_result_label.config(text="Invalid input")

# Then in convert():
def convert():
    if conversion_type.get() == 1:
        miles_to_kilometer()
    else:
        kilometer_to_miles()

window = Tk()
window.title("Mile to Km Converter")
window.config(padx=20, pady=20)

# Variables for checkboxes
mile_km_var = IntVar()  # Mile to Kilometer
km_mile_var = IntVar()  # Kilometer to Mile

conversion_type = IntVar(value=1)  # Default to Mile to Kilometer

Radiobutton(window, text="Mile to Kilometer", variable=conversion_type, value=1).grid(row=0, column=0, sticky="w", pady=5)
Radiobutton(window, text="Kilometer to Mile", variable=conversion_type, value=2).grid(row=1, column=0, sticky="w", pady=5)

# Entry field
user_input = Entry(width=10)
user_input.grid(row=2, column=1, padx=5, pady=10)

# Labels - dynamically updated
miles_label = Label(text="Miles")
miles_label.grid(row=2, column=2)

is_equal_label = Label(text="is equal to")
is_equal_label.grid(row=3, column=0)

kilometer_result_label = Label(text="0", width=10)
kilometer_result_label.grid(row=3, column=1)

kilometer_label = Label(text="Km")
kilometer_label.grid(row=3, column=2)

# Calculate button
calculate_button = Button(text="Calculate", command=convert, width=10)
calculate_button.grid(row=4, column=1, pady=10)

window.mainloop()