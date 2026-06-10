
print(__name__)

#empacotamento é usado para transformar varios vaores em um unico valor
#e
#desempacotamento é usado para tranformar um unico valor um vários valores





dict_1={"nome": "Alice", "sobrenome": "Smith"}
dict_2={"nome2": "Bruno", "sobrenome2": "Silva"}
dict_3={"nome3": "Catherine", "sobrenome3": "Jones"}
dict_4={"nome4": "Diego", "sobrenome4": "Santos"}
dict_5={"nome5": "Elena", "sobrenome5": "Petrov"}

print(dict_1,dict_2,sep="/\n")

dict_all={**dict_1,**dict_2,**dict_3,**dict_4,**dict_5,}

print(dict_all)


#normalmente os argumentos são passadoa para as funções dessa maneira
#*args e **kwargs
def mostro_argumentos_nomeados(*args,**kwargs):
    print(f"Não nomeados : {args}")
    for key,value in kwargs.items():
        print(key,value)


mostro_argumentos_nomeados(**dict_all)