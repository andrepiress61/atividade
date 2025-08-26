#Solicite a altura e a largura de um retângulo e exiba o perímetro.

print ("--"*20, "Perimetro do Retangulo" , "--"*20)
altura = float(input("Digite a altura do retangulo:"))
largura = float(input("Digite a largura do retangulo:"))
perimetro = 2 * (altura + largura)
print(f"O perimetro do retangulo é: {perimetro}")
