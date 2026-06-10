produtos=[{"name": "Produto05","preco":10.00},
{"name": "Produto01","preco":22.32},
{"name": "Produto03","preco":10.11},
{"name": "Produto02","preco":105.87},
{"name": "Produto04","preco":69.90},
]






#list2=sorted(produtos)

#print(list2)


#print("aula 135/Ele fez alguma coisa para configurar o sorted para ser usado com dicionarios")

def ordena_preco(key):#define a função
    return key["preco"]


produtos.sort(key=ordena_preco)
#sort ordena coforme os preços como configurado na função

for c in produtos:#escreve o preço e aumenta ele em 10%
    print(c["preco"])
    c["preco"]=c["preco"]+c["preco"]*0.1
    print(f"{c["preco"]:.2f}")
    print()



def ordena_name(key):#define a função
    return key["name"]


produtos.sort(key=ordena_name)  


for c in produtos:#escreve o preço e aumenta ele em 10%
    print(c["name"])
    print()