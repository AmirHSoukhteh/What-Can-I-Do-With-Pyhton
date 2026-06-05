from tkinter import *
import requests

def get_quote():
    r = requests.get("https://api.whatdoestrumpthink.com/api/v1/quotes/random")
    data = r.json()
    quote = data["message"]
    canvas.itemconfig(quote_text, text=quote)



window = Tk()
window.title("Trump Says...")
window.config(padx=50, pady=50)

canvas = Canvas(width=300, height=414)
background_img = PhotoImage(file="background.png")
canvas.create_image(150, 207, image=background_img)
quote_text = canvas.create_text(150, 207, text="Trump Quote Goes HERE", width=250, font=("Arial", 20, "bold"), fill="#4F3C1D")
canvas.grid(row=0, column=0)

Trump_img = PhotoImage(file="Trump.png").subsample(10, 10)
Trump_button = Button(image=Trump_img, highlightthickness=0, command=get_quote, bg="black")
Trump_button.grid(row=1, column=0)

window.mainloop()