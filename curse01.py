
print(__name__)

# x=5
# y = None

# #nunca crie variaveis dentro deu uma estrtutura condicional se for usa-las fora da estrutura
# # em vez disso crie a variavel no inicio e antribua o valor None a elas 
# # e quando entrar na estrutura você muda o valor da variavel


# list_cpf=[]
# multiplication=[]
# result=0
# result_time_10=0
# split_rest=0
# while True:
#     cpf=(input(f"Input the CPF:")).replace('.','').replace('-','')
#     print(cpf)

#     if len(cpf) > 9:
#         print("CPD too long")
#     elif len(cpf) <9:
#         print("CPF too short")
#     else:    
#         for c in cpf:
#             list_cpf.append(int(c))

#         print(list_cpf)



#         for count in range(10,1,-1):
#             multiplication.append(list_cpf*count)
#             print(count)
            

#         result=sum(multiplication)
#         result_time_10= result * 10
#         split_rest = result_time_10 % 11

#         if split_rest > 9:
#             split_rest = 0
#         print("Do you wanna continue?")
#         quit=(input("Press [Y] to quit and [N] to continue.")).upper().strip()
#         if quit ==  "N":
#             break
#         elif quit == "Y":
#             print("Continuing...")




# print(result)
# list_cpf.clear()


#é possivel definir funções dentr de outras funções
#e é possivel retornar um chamado de função no retorno de outra função

# args=[1,2,3,4,5,6,7,8,9]

# def mult(*args):
#     total=1
#     for count in args:
#         total*=count
#         print(total)
#     return total
# mult(*args)

# result=mult(*args)
# print(f"Quote {result}")

# def even(number):
#     if number % 2 == 0:
#         return "Even"
#     return "Odd"
# type=even(result)
# print(type)


# def mult_2(number):
#     result=1
#     result=number*2
#     return result

# def mult_3(number):
#     result=1
#     result=number*3
#     return result

# def mult_4(number):
#     result=1
#     result=number*4
#     return result


# one_2=mult_2(5)
# one_3=mult_3(5)
# one_4=mult_4(4)

# print(one_2)
# print(one_3)
# print(one_4)

def make_mult(number):
    def mult(times):
        return number * times
    return mult    

one=make_mult(3)
print(one(6))
