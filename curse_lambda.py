
print(__name__)


#Use-a sempre que você precisar de uma função rápida e facil 
# em um contexto específico, 
# evitando a complexidade desnecessária de definir funções completas.


#é bom para simplificar o código




#Em uma lista de numeros o python sabe como ordenar
# number_list=[1,2,3,5,7,9,11,13,17,23,29,31,3,5,2,7,3,4,5,6,7,3,1,3,0]

# number_list.sort()

# #print(number_list)
# number_list.sort(reverse=True)
#print(number_list)


#mas em uma lista de dicionarios ele não sabe ordenar
dict_list=[
    {"nome": "Alice", "sobrenome": "Smith"},
    {"nome": "Bruno", "sobrenome": "Silva"},
    {"nome": "Catherine", "sobrenome": "Jones"},
    {"nome": "Diego", "sobrenome": "Santos"},
    {"nome": "Elena", "sobrenome": "Petrov"}
]

#função para ordenar
#def order(item):
    #return item["nome"]#ordem por nome
    #return item["sobrenome"]#ordem por sobrenome


def exibir(lista):
    for item in lista:
        print(item)
    print()

#dict_list.sort(key=order)

dict_list.sort(key=lambda item:item["nome"])#key=lambda item:item["sobrenome"]

#e se você quisesse criar uma nova lista poderia usar
nova_lista=sorted(dict_list,key=lambda item:item["nome"])#sorted cria uma nova lista ordenada
nova_lista2=sorted(dict_list,key=lambda item:item["sobrenome"])

exibir(nova_lista)
exibir(nova_lista2)





######################


def executa(funcao,*args):
    return funcao(*args)

def soma(x,y):
    return x+y



print(executa(
    #função/argumentos
    #lamba x,y é o mesmo que função(x,y)
            # em vez de usar return a lamba usa : para retornar
            #após os : é o retornavel
            #após a função são os parametros dos argumentos
    lambda x,y:x+y,2,3),


    executa(soma,2,3),
    soma(2,3)
)


