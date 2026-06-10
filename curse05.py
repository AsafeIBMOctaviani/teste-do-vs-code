import os
#del é usado para deletar itensa na posição desejada
#pop remove o ultimo elemento da lista


input_groceries=[]
groceries=None

while True:
    print("""Quote 

          
[1]-Input
[2]-Delete
[3]-list
quote 99 to quit.""")
    option=(input("Input your quote:"))
    option=int(option)
    if option == 1:
        groceries=input("Input your groceries quotes:").lower()
        input_groceries.append(groceries)
    elif option == 2:
        groceries=input("Input your groceries pop quotes:")
        if groceries in range(0,len(input_groceries)):
            del input_groceries[groceries]
        else:print(f"Quote There is not iten called{groceries}")
    elif option == 3:
        for pos,val in enumerate(input_groceries):
            print(f"Quote {pos}={val}")
    elif option == 99:
        break
    else:
        print(f"Quote a valid quote")

print(input_groceries)

secret_word="rosquinha"
d=0
accerted_letters=''
wrong_letters=''
attempts=0





while True:

    if attempts == 0:
        print("*"*(len(secret_word)))
        print("-"*20)
    else:
        print()
        print("-"*20)
    attempts+=1
    letter=(input("Input the letter:")).lower()
    if len(letter)> 1:
        print("Por favor ensira apenas uma letra")
    elif not letter:
        print("Por favor insira ao menos uma letra")
    if letter in secret_word:
            accerted_letters+=letter
    else: wrong_letters+=letter

    
    maked_word=''
    for c in secret_word:
        if c in accerted_letters:
            maked_word+=c
            
        else:
            maked_word+="*"
    print(maked_word)    

    if maked_word ==  secret_word:
        os.system("cls")
        break 
print(f"Congratulations the wor was {secret_word}")
print(f"You have {attempts=}")
    
