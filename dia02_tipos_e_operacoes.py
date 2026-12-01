# Dia 2 - Tipos de dados, conversões, operações matemáticas e f-strings

# Indexação de strings
print("Hello"[0], "Hello"[-1])

# Tipos de dados
print(type(124), type(False), type(12.24), type("Kelson"))

# Concatenação vs. soma
print("123" + "456")            # 123456
print(int("123") + int("456"))  # 579

# Operações (ordem: parênteses, potências, multiplicação/divisão, soma/subtração)
print(24 % 5, 24 ** 3, 24 // 5, 3 * 3 + 3 / 3 - 3)

# Exercício: calculadora de IMC
weight = 84
height = 1.65
bmi = weight / (height ** 2)
print(int(bmi), round(bmi), round(bmi, 3))

# f-strings
score = 0
height = 1.7
is_winning = True
print(f"Your score is {score}, your height is {height}, you are winning: {is_winning}")
