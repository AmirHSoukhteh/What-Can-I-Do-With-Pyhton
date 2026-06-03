import smtpdlib
import datetime as dt
import random

# you have base on your account provider(google, yahoo, ...) check how can set security setting.
# To can actually send email from other app like python
# It's on you search it

my_email = ""
password = ""

now = dt.datetime.now()
weekday = now.weekday()
if weekday==0:
    with open("quotes.txt") as file:
        all_quotes = file.readlines()
        quote = random.choice(all_quotes)
    
    with smtpdlib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
        from_addr = my_email,
        to_addrs="target gmail",
        msg = "Subject:Hello\n\nThis is the body of my email" 
        )

        motivation






















# --------------------------------------------How to send email--------------------------------------

# with smtpdlib.SMTP("smtp.gmail.com") as connection:
#     connection.starttls()
#     connection.login(user=my_email, password=password)
#     connection.sendmail(
#         from_addr = my_email,
#         to_addrs="target gmail",
#         msg = "Subject:Hello\n\nThis is the body of my email"    
#     )