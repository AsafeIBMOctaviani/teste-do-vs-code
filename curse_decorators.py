


#função decoradora
def MakeFunction(funct):
    def intern(*args, **kwargs):
        print("Vou te decorar")
        for arg in args:
            IsString(arg)


        
        result = funct(*args, **kwargs)
        print(f"O seu resultado foi {result}")
        print("Agora vcê foi decorada!")
        return result
    return intern



def CounterString(string):
    return string[::-1]


def IsString(param):
    if not isinstance(param,str):
        raise TypeError("Param deve ser uma string.")


checking_param_string=MakeFunction(CounterString)
str1=checking_param_string("porta")
print(str1)















#Decoradores

#func = Soma
def Decoradora(func):
    print("Decoradora 1")

    def Aninhada(*args, **kwargs):
        print("Aninhada")
        res= func(*args, **kwargs)
        return res
    return Aninhada



@Decoradora#Wuando eu coloco a decoradora aqui
#o python passa essa minha função soma como parametro da função decoradora
def Soma(x,y):
    return x+y





a= Soma(10,5)


print(a)


