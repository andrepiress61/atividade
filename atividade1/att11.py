#Crie um sistema que receba um número e exiba o seu antecessor e o seu sucessor.

print ("--"*20, "Antecessor / Sucessor" , "--"*20)
numero = (int(input("Digite um numero: ")))
print(f" Esse é seu numero: {numero}")
ant = numero - 1 
suc = numero + 1 

print (f" O antecessor do numero é {ant}")
print (f" O sucessor do numero é {suc}")
