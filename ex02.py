



# def fora(x):
#     print("função externa é responsável pelo armazenamento das variaveis")
#     a=x#free vars por qu eé uma variavel definida fora da função



#     def dentro():
#         print("As funções interns são responsáveis por fazer algo com as variaveis da função externa")
#         #print(locals())
        

#         return a # pode ser usada dentro da função
#     return dentro #sem o () o python não executa essa função



# dentro1= (fora(19))
# print(dentro1()) #Por isso adicionamos os () aqui

def Zipper():
    print("função externa é responsável pelo armazenamento das variaveis")
    list1=["Brasilia","Piaui","Belo Horizonte"]
    list2=["SL","PR","RJ","AM"]
    list3=[]
    
    
    


    def dentro():
        print("As funções internas são responsáveis por fazer algo com as variaveis da função externa")
     
        if len(list1) < len(list2):
            maximum = len(list1)
        else: maximum = len(list2)
        #List compreention with tuples
        list3=[(list1[c],list2[c]) for c in range(0,maximum)]

        

        return list3 # pode ser usada dentro da função
    return dentro()#Podemos adcionar os () aqui ou quando chamarmos a função



dentro1= (Zipper())
print(dentro1)