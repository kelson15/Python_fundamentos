# Dia 3 - Condições encadeadas e várias condições seguidas

print("Welcome to the Rollercoaster!")
height = int(input("What is your height in centimeters? "))

if height >= 120:  # corrigido: antes estava 500 cm, que ninguém atinge
    print("You can ride the Rollercoaster!")
    age = int(input("How old are you? "))
    if age < 12:
        bill = 5
        print("Child tickets are €5.")
    elif age <= 18:
        bill = 7
        print("Youth tickets are €7.")
    else:
        bill = 12
        print("Adult tickets are €12.")
    # corrigido: o valor guardado em "bill" não batia certo com o preço anunciado

    wants_photo = input("Would you like to take a photo? (y/n) ")
    if wants_photo == "y":
        bill += 3  # a foto custa mais 3 €

    print(f"Your total bill is €{bill}.")
else:
    print("Sorry, you have to grow taller before you can ride.")
