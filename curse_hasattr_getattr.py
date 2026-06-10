
print(__name__)

#se você digitar uma classe como string/float/int e após isso
#digitar um . aparece o as sujestções do VScode para essa classe
#como string.



string="bobson"

metodo="upper"
#hasattr checa se um método existe dentro de um objeto escolhido

#if hasattr(string,"upper"):
if hasattr(string,metodo):
    print(getattr(string,metodo)())
    #Se nome_do_atributo existir no objeto, 
    #getattr retornará o valor desse atributo
    print(" o método upper existe no seu objeto string")