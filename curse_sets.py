print(__name__)

# s1=set("Asafe")# set vazio
# s2={"Asafe",1,2,3,4,5,6,7,8,9,5,5,6,4,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25}#set com dados
# s3={"Tijolo",43}
# #Sempre que for criar um set dessa maneira 
# #é necessário já atribuir os valores no inicio

# #Os sets eliminam valores duplecados

# #Os sets não aceitam valores mutáveis dentro deles como listas e dicionarios

# #Os sets não possuem indices ex:s1[0]
# print(s1)
# print(s2)
# s3.add("pedra")#é possivel adicionar valores nos sets UM DE CADA VEZ
# print(s3)
# s3.update(("Olá mundo!",8888))#é possivel adicionar valores nos stes vários valores
# print(s3)
# s3.discard(8888)#Remove um valor do set
# print(s3)
# s3.clear()#limpa o set

# print(s3)



# set_01={1,2,3}
# set_02={2,3,4}
# set_03=set_01 | set_02 #Union
# print(set_03)
# set_04= set_01 & set_02 #intersection
# print(set_04)
# set_05= set_01 - set_02 #diferença
# print(set_05)
# set_06= set_01 ^ set_02 #diferença simétrica
# print(set_06)



lista_de_listas = [[1, 2, 2, 3, 4, 4, 5],
[10, 10, 11, 12, 12, 12, 13],
[7, 8, 9, 7, 8, 9],
[0, 0, 1, 2, 3, 3, 3, 4],
[1,2,3,4,5,6,7,8,9,0],]


# for c in list1:
#     if c not in list6:
#         list6.append(c)
#     else:
#         duplicate_list.append(c)
    

# if not list6:
#     print(-1)

#     print(c)
# print(list6)
# print(duplicate_list)
# print(f"The first duplication is {duplicate_list[0]}")
# def find_duplicate(*list):
#     list6=[]
#     list7=[]
#     duplicate_list=[]
#     for list in list1:
#             for count in range(0,len(list)):
#                 #print(list[count])
#                 if list[count] not in list6:
#                     list6.append(list[count])
#                     continue
                    
#                 #else:
#                 duplicate_list.append(list[count])
#             list7.append(duplicate_list.copy())
#             #aqui eu posso criar uma outra lista 
#             # para adicionar só os umeros unicos da lista6
#             duplicate_list.clear()
#             list6.clear()
#     if not list7:
#         list7 = -1
#     return list7
    



# #print("list6")
# #print(list6)
# final_list = find_duplicate(list1)
# print(final_list)
# #print(duplicate_list)

def encontra_primeiro_duplicado(lista_de_inteiros):
    numeros_checados=set()
    primeiro_duplcado=-1

    for numero in lista_de_inteiros:
        if numero in numeros_checados:
            primeiro_duplcado = numero
            break
        numeros_checados.add(numero)

    return primeiro_duplcado

for lista in lista_de_listas:
    print(
        lista,encontra_primeiro_duplicado(lista)
    )
