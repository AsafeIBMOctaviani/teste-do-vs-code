import sys

print(__name__)

#Iteráveis: São objetos que podem ser percorridos em um loop, 
#como listas, strings, tuplas e dicionários.

#terators: São o mecanismo que permite a iteração. 
# Um iterator é um objeto que produz um valor por vez,



iterable=["I","Have","the","Iterator"]
iterator=iterable.__iter__()
iterator=iter(iterable)
#Um iterator só sabe me eentregar o próximo valor do iteravel


###print(next(iterator))
###print(next(iterator))

list=[n for n in range(0,1000)]
#conforme a lista é criada ela salva todos os valores na memória
#isso é benéfico pois você pode acessar qualquer valor em qualquer momento
#mas é malefico pois ocupa muita memória
generator=(n for n in range(0,1000))
#mesmo conforme o generator é criar ele só me entrega um valor por vez
#isso é benéfico pois ocupa pouco espaço na memória
#mas é maléfico pois só e possivel acessar um valor de cada vez



#tamanho na memória
###print(sys.getsizeof(generator))#bites
###print(sys.getsizeof(list))#bites
#print(generator)#lugar na memória
###print(next(generator))#valor do generator



def gerador(n=0,max=10):#Toda função om yield é uma generatorfucntion
    while True:
        yield n
        
        n+=1
        if n >=max:
            return
    

# def gerador(n=0):#Toda função om yield é uma generatorfucntion
#     yield 1 #Pausar a função
#     print("continuing...")
#     yield 2
#     print("again")
#     yield 3
#     print("finishing...")
#     return "END"


gen=gerador(max=1444)

print(gen.__iter__())

# print(next(gen))
# print(next(gen))
# print(next(gen))

for n in gen:
    print(n)