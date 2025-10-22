import os

os.system('clear')

dia = 3

match dia:

    case 1:
        print ("Domingo")
    case 2:
        print ("Segunda-feira")
    case 3:
        print ("Terça-feira")  
    case 4:
        print ("Quarta-feira")
    case _:
        print ("outro dia")
    
