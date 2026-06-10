# import time
print(__name__)

# number:(input("What is your number?")) or "Don't have number"
# print(number)

NUMBER_FIX= 4
#Quando temos uma variavel que não vai mudar em nenhum momento do código 
# usamos apenas letras maiúsculad para nomear essa variável

number_float= float(input('Number_float:')) or "Don't have number"
print(id(number_float))#id da variavel na memória
print(f"{number_float:.2f}")
#método round é usado para arredondar valores
print(round(number_float))
print("#"*20)
number1= int(input("Number1:")) or 0
print(f"{number1:>10}")
print(f"{number1:->10}")
print(f"{number1:>10}.")
print(f"{number1:->10}.")
print(f"{number1:-^10}.")
print(f"{number1:^10}.\n")


if number1>= 5 or \
    number1 <5:
    print("\033[31mPodemos usar a \ para dividir uma linha de código em python que o código vai continuar\033[m")

print("#"*20)
variavel_condicional= number1>=5 and float(number_float)
#Se A for falsy → retorna A (o primeiro que “falhou”).
#Se A for truthy → retorna B (o último avaliado).


variavel_condicional2= number1 >=5 or float(number_float)
print(variavel_condicional)

#Se A for truthy → retorna A (já é suficiente; não avalia B).
#Se A for falsy → retorna B (o último avaliado).





#Dá para colocar uma condição direeto na linha do input para verificar se o usuario não digitou nada
#Ou colocar um valor padrão para o caso do usuario não digitar nada usar o operador OR



#Se eu fizer uma str com aspas duplas eu posso usar aspas simples nela 
# e se eu fizer uma str com aspas simples eu posso usar asas duplas
#Isso pe util para fazer as contrações do ingles
print("#"*20)
print("debbuger")
print(f"OI {number}")
print(f"oi {number=}")
print( True and True and True)
print(True and False and True)