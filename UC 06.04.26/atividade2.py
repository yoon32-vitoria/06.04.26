numeros = []

# Entrada de dados
for i in range(8):
    numeros.append(int(input(f"Digite o {i+1}º número: ")))

# Verificar repetidos
print("\nNúmeros repetidos:")

ja_mostrados = []

for num in numeros:
    if num not in ja_mostrados:
        quantidade = numeros.count(num)
        if quantidade > 1:
            print(f"O número {num} apareceu {quantidade} vezes")
            ja_mostrados.append(num)

# Caso não haja repetidos
if all(numeros.count(num) == 1 for num in numeros):
    print("Nenhum número repetido.")