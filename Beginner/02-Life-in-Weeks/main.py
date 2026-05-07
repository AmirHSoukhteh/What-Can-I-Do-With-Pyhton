age = int(input("What is your current age? "))

print("let's think You will happily live until 90")

years = (90-age)
month = years*12
week = years*52
day = years*365

print(f"You have: \n{day} days, \n{week} weeks, \
    \n{month} months and \n{years} years left")