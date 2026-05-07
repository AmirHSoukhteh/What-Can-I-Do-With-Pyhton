#1. Create a greeting for your program
print("Welcome to BMI calculator.")

# getting user input as hight and weight
hight = float(input("Enter your hight (m): "))
weight = float(input("Enter your weight (kg): "))
    

#calculate bmi
bmi = weight//(hight**2)

# get the bmi result
print("\nYour Body Mass Index is: \t")
if bmi < 18.5:
    print("Under Weight")

elif 18.5 <= bmi < 25:
    print("Normal")

elif 25 <= bmi < 30:
    print("Over Weight")

elif 30 <= bmi < 35:
    print("Obese")

else:
    print("Etremely Obese")
