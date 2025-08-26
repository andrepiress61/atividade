#Crie um sistema que receba um número e mostre o seu dobro, triplo, e raiz quadrada.

print ("--"*20, "Numero / Dobro / Triplo / Raiz Quadrada" , "--"*20)

numero = float(input("Digite um numero: "))
print(f" Esse é seu numero: {numero}")  
dobro = numero * 2
triplo = numero * 3
raiz = numero ** (1/2)
print(f" O dobro do seu numero é: {dobro}")
print(f" O triplo do seu numero é: {triplo}")
print(f" A raiz quadrada do seu numero é: {raiz}")

