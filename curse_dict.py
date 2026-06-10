
print(__name__)

dicionario={}

dicionario['nome']= 'Luiz Otávio'

if dicionario.get("Nome"):
    ...#Se existir essa chave no dicionario se não retorna None


if dicionario.get("Nome") is None:
	print("A chave não existe")
else:
	print("A chave existe")
	
dicionario.setdefault("idade",None) #Caso você não tenha a chave no seu dicionario você pode configurar um valor #padrão para a chave que nesse caso foi None

dicionario_02 = dicionario.copy()#Faz uma shallow copy do seu dicionario ou seja copia todos os valores para o outro #dicionaro mas os valores mutáveis ele conecta entre os 2 dicionarios

import copy

dicionario_03 = copy.deepcopy(dicionario) #Cria uma copia dos valores mutaveis e imutaveis

dicionario.pop("nome")#deleta a chave citada

dicionario.update({

	"nome":"novo_nome",
	"nova_chave":"nova_chave"


})#faz um update no dicionario também funciona com listas e tuplas

dicionario.update(nome="novo_nome",nova_chave="nova_chave")#faz o mesmo que o anterior


asks=[{
	'ask':'What is the meaning of thrill?',
	'options':['Postwerior',"Ao redor","Em torno de","Forte emoção"],
	"answer":4
	},
	{
		"ask":"What is the meaning of Lay?",
		"options":["renegado","Citar","Gostoso","Deitar algo"],
		"answer":4
    },
	{
		"ask":"What is the meaning of Swing",
		"options":["Pensei","Deslizar","Balançar","ligeiro"],
		"answer":3
    }



]
cont=1
while True:
    try:
        for c in asks:
            print(c["ask"])
            
            for a in c["options"]:
                print(f"[{cont}]-{a}")
                cont+=1
            cont=1

            quest01=input("Which is the right option?")#Para os casos de verificação 
            #se é um interio 
            #considerar usar o variavel.isdigit()
            quest=int(quest01)

            if quest01 not in c["options"]:
                 raise ValueError

            if quest == c["answer"]:
                print("Congratulations!!!")
            else:print(f"Sorry you wrong the right answes was {c["answer"]}")
            print(c["answer"])

    except ValueError:
        print("Please input a valid number!")

    quit=(input("Enter [N] to quit or [Y] to stay:")).upper()
    if quit == "N":
         break

