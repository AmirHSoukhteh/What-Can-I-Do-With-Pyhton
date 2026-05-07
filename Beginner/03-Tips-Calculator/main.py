#1. Create a greeting for your program
print("Welcome to tip calculator.")

#2. Ask the user what is amount of total bills?
bill = float(input("What was the total bills? $"))

#3. Ask the user what is percentage of tip you like to pay?
tip = int(input("What percentage tip would you like to give? 10, 12 or 15: "))

#4. Bills will divide between how many people?
people = int(input("How many people to split the bill? "))

#5. Do math, calculate how much each one should pay!
bill_with_tip = tip/100 * bill + bill

bill_per_person = bill_with_tip/people
final_amount = "{:.2f}".format(bill_per_person)

print(f"Each person should pay: ${final_amount}")

