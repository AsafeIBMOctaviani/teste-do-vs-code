    
print(__name__)


#Posso usar o método .copy() para listas
word01, word02, word03, word04=['quote','pretend','Around','Thrill']
word0001, *rest, penultimo, ultimo=['quote','pretend','Around','Thrill','over','cross','throught']

list01=['ball','yammi','intead','pretend','cue','around','thrill','quote']
print(*list01)
pos=0
for c in list01:
   
    print(c)
    print(f'Quote the {c} is in {pos} position  quote')
    pos+=1

print(f'Qoute {word01} quote')
print(f'Qoute {word02} quote')
print(f'Qoute {word03} quote')
print(f'Qoute {word04} quote')

print(f'Qoute {word0001} quote')
print(f'Qoute {rest} quote')

for pos,val in enumerate(list01):
    print(f"Quote {pos} quote")
    print(f"Quote {val} quote")


for pos1,val1 in enumerate(list01,start=33):
    print(f"Quote {pos1} quote")
    print(f"Quote {val1} quote")


print("\t Quote Contra-barra t quote")

lista_unida='-'.join(list01)
print(lista_unida)

for item in list01:
    if isinstance(item,set):
        item.add(5)
    if isinstance(item,str):
        print(item.upper(),isinstance(item,str))

    if isinstance(item,(int,float)):
        #quando você passa mais de um parametro para dentro da função isinstance
        # você diz essa classe OU essa outra
        print(item)
#join é usado para juntar os valores de um iteravel 
# podendo ser uma lista ou uma str 
# e separa-los com o qu eestiver na str do join