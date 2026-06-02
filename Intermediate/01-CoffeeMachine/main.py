MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18
        },
        "cost": 1.5
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "coffee": 24,
            "milk": 150
        },
        "cost": 2.5
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "coffee": 24,
            "milk": 100
        },
        "cost": 3
    }
}

resources = {
    "water": 3000,
    "coffee": 2000,
    "milk": 1000
}

profit = 0

# Check resource sufficient
def is_resources_sufficient(order_ingredients):
    """"""
    for item in order_ingredients:
        if order_ingredients[item] > resources[item]:
            print(f"​Sorry there is not enough {item}.")
            return False
    return True


# Report 
def report():
    """Return the total calculated from coins inserted"""
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}")
    print(f"Money: ${profit}")


# Process coins
def process_coins():
    print("Please insert coins.")
    total = int(input("How many quarters ($0.25): ")) * 0.25
    total += int(input("How many dimes = ($0.10): ")) * 0.1
    total += int(input("How many nickles = ($0.05): ")) * 0.05
    total += int(input("How many pennies = ($0.01): ")) * 0.01
    return total


# Check transaction successful?
def is_transaction_successful(money_received, drink_cost):
    """Return True when the payment is accepted, or False if payment not accepted."""
    if money_received >= drink_cost:
        global profit
        profit += drink_cost
        change = round(money_received-drink_cost, 2)
        if change != 0:
            print(f"Here is ${change} dollars in change.")
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False


# Make Coffee.
def make_coffee(drink_name, order_ingredients):
    """Deduct the required ingredients from the resources."""
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Here is you'r {drink_name} ☕. Enjoy")


is_on = True
while is_on:
    choice = input("​What would you like? (espresso/latte/cappuccino):​ ")
    if choice == 'off':
        is_on = False
    elif choice == 'report':
        report()
    else:
        drink = MENU[choice]
        if is_resources_sufficient(drink['ingredients']):
            payment =  process_coins()
            if is_transaction_successful(payment, drink['cost']):
                make_coffee(choice, drink['ingredients'])
            

