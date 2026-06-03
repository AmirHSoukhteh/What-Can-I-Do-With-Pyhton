#To run and test the code you need to update 4 places:
# 1. Change MY_EMAIL/MY_PASSWORD to your own details.
# 2. Go to your email provider and make it allow less secure apps.
# 3. Update the SMTP ADDRESS to match your email provider.
# 4. Update birthdays.csv to contain today's month and day.

import smtpdlib
import datetime as dt
import random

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