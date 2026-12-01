# Dia 3 - Encomenda de pizza (exercício que deixei a meio e terminei aqui)

print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ").upper()
pepperoni = input("Do you want pepperoni on your pizza? y/n: ")
extra_cheese = input("Do you want extra cheese? y/n: ")

bill = 0
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 25
else:
    print("Invalid size, please choose S, M or L.")

if pepperoni == "y":
    bill += 2 if size == "S" else 3

if extra_cheese == "y":
    bill += 1

print(f"Your final bill is €{bill}.")
