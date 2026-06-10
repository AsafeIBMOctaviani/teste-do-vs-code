# import time,sqlite3


# while_condition= 1
# duplicate_set = set()
# exit_condition = ""
# database_conection = sqlite3.connect("database_ex132.db")
# cursor = database_conection.cursor()#Permite executar comandos em SQL



# cursor.execute(#Comando SQL, PRIARY KEY é o indice da tabela 
#     """
#     CREATE TABLE IF NOT EXISTS usuarios (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         nome TEXT,
#         idade TEXT
#     )
# """
# )
# database_conection.commit()#Salvar os dados da base

# #LOGIN
# while while_condition == 1:

#     print("-------------LOGIN----------------")
#     user_name=input("User name:")
#     User_age= input("Enter your age:")
#     print("[Y] Save [N] Unsave")
#     login_save = input("Save:").upper().strip()
#     if login_save ==  "Y":
#         #Salvar na data base
#         cursor.execute( #Executa o comando
#             "INSERT INTO usuarios (nome, idade) VALUES (?, ?)",
#             (user_name, User_age)
#         )
#         database_conection.commit()#salva a alteração
#         break
#     elif login_save == "N":
#         print("Dados não foram salvos. Prosseguindo...")
#         break
#         #Não savar na data base
#     else:
#         print("ERROR! Opção inválida.")
    
#     #Break



def find_duplicate(list):
    list_cleared=[]
    for c in list:
        set_clear=set(c)
        list_cleared.append(set_clear)
    return list_cleared
    print(f"valores duplicados:{list - duplicate_list}")


list_full=[[1, 2, 2, 3, 4, 4, 5, 6, 6, 7],
["Python", "SQL", "Python", "Java", "C++", "Java", "HTML", "CSS", "HTML", "JS"],
["Y", "Y", "N", "Y", "N", "N", "ERROR", "Y", "ERROR", "N"],
[10, 20.5, 10, 30, 20.5, 40, 50, 50, 60, 70],
[10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
]

print(list_full)
print("--------------------------")
list_full_clear=find_duplicate(list_full)
print(list_full_clear)




        
    


# while while_condition == 1:
#     print(f"Hello {user_name}!")
#     enter_duplicate_set = input("Enter a value to be added to set: ")
#     if enter_duplicate_set in duplicate_set:
#         print("Value already exists in set. Please enter a different value.")
#     duplicate_set.add(enter_duplicate_set)
#     print("Exit program?\n[Y] to exit [N] to stay",end="")
#     exit_condition = input(":").upper().strip()
#     if exit_condition == "Y":
#         while_condition = 0
#         print("Exiting program...")
#     elif exit_condition == "N":
#         time.sleep(1)
#         print("Loading.")
#         time.sleep(1)
#         print("Loading..")
#         time.sleep(1)
#         print("Loading...")
#     else:print("!ERROR!")


    
# database_conection.close() #Fecha o caminho entre a base e o programa
        

    







# print(duplicate_set)
# data_amount_set=len(duplicate_set)
# print(data_amount_set)

# #HOME
