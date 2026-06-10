import os

print(__name__)


name='Asafe Octaviani'


# for c in name:
#     print(c)


true1=True
while true1:
    sair=input("Enter [S] to quit.").upper().startswith('S') #Se a str sair começar com S o resultado será True
    print(sair)
    break


try:
    print("Aqui é gerado um erro por não ter conteudo ")
except:
    print("Aqui é gerado um erro por não ter conteudo ")
    
try:
    ...#elipsis 
    #é usado para preencher um espaço que ainda não posusi códifo e não faz nada
except:
    ...#elipsis
     #é usado para preencher um espaço que ainda não posusi códifo e não faz nada



def erro_divide_por_zero(num=None):
    if num == 0:
        raise ZeroDivisionError("Usuario está tentando dividir por 0")

def erro_nome(name=None):
    if not name or name != str:
        raise NameError("Usuario não digitou um nome valido")
    return True


try:
    print("Tente")

    name=input("Enter your name")
    if not name:
        raise NameError("Usuario não digitou um nome")
    number1= float
    number2=0
    number1/number2



except ZeroDivisionError:
    print("Se der erro")
    print("Impossivel dividir por 0")
    
except NameError:
    print("Se der erro")
    print("Nome não definido")

except (TypeError, IndexError):
    print("Se der erro")
    print("Podemos usar uma unica exeception para tratar mais de um erro")

except Exception as error:
    print("Se der erro")
    print(f"Mensagem: {error}")
    print(f"Namw: {error.__class__.__name__}")

else:
    print("Se NÃO der erro")

finally:
    print("Finalmente")
    print("continuing...")
