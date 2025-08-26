#Peça o valor de um produto e exiba o valor após aplicar um desconto de 10%.
print ("--"*20, "Desconto de 10%" , "--"*20)
valor = float(input("Digite o valor do produto: "))
desconto = valor * 0.10
valor_final = valor - desconto
print(f"O valor com desconto é: {valor_final}")