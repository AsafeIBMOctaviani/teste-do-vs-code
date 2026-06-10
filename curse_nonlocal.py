

#closure
#função externa e funções internas
def fora(x):
    print("função externa é responsável pelo armazenamento das variaveis")
    a=x#free vars por qu eé uma variavel definida fora da função



    def dentro():
        print("As funções interns são responsáveis por fazer algo com as variaveis da função externa")
        #print(locals())
        

        return a # pode ser usada dentro da função
    return dentro



dentro1= (fora(10))
# dentro2= fora(20)


print(dentro1())
# print(dentro2())


def concatenar(initial_string):
    final_value= initial_string
    def intern(concatern_value=""):

        nonlocal final_value
        #Como essa variavel não é do escopo interno
        # não é possivel alterar o seu valor somente lê-lo
        #por isso é necessário informar o python 
        # de que essa variavel não pertence a esse escopo com o nonlocal

        final_value += concatern_value
        return final_value
    return intern


c= concatenar("a")
print(c("b"))
print(c("c"))
print(c("d"))




final_value = c()
print(final_value)