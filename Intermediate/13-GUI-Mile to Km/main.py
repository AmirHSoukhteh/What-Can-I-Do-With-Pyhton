from tkinter import *

def miles_to_kilometer():
    mile = miles_input.get()
    km = float(mile)*1.60934
    kilometer_result_label.config(text=f"{round(km, 2)}")

    


window = Tk()

window.title("Mile to Km Converter")
window.config(padx=20, pady=20)

miles_input = Entry(width=7)
miles_input.grid(row=0, column=2)

miles_label = Label(text="Miles")
miles_label.grid(row=0, column=3)

is_equal_label = Label(text="is equal to")
is_equal_label.grid(row=1, column=1)

kilometer_result_label = Label(text="0")
kilometer_result_label.grid(row=1, column=2)
kilometer_label = Label(text="Km")
kilometer_label.grid(row=1, column=3)

calculate_button = Button(text="Calculate", command=miles_to_kilometer)
calculate_button.grid(row=2, column=2)











window.mainloop()