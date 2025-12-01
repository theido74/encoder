TABLE = []
DIC = {
    "a": "f",  # a + 5 = f
    "b": "g",  # b + 5 = g
    "c": "h",  # c + 5 = h
    "d": "i",  # d + 5 = i
    "e": "j",  # e + 5 = j
    "f": "k",  # f + 5 = k
    "g": "l",  # g + 5 = l
    "h": "m",  # h + 5 = m
    "i": "n",  # i + 5 = n
    "j": "o",  # j + 5 = o
    "k": "p",  # k + 5 = p
    "l": "q",  # l + 5 = q
    "m": "r",  # m + 5 = r
    "n": "s",  # n + 5 = s
    "o": "t",  # o + 5 = t
    "p": "u",  # p + 5 = u
    "q": "v",  # q + 5 = v
    "r": "w",  # r + 5 = w
    "s": "x",  # s + 5 = x
    "t": "y",  # t + 5 = y
    "u": "z",  # u + 5 = z
    "v": "a",  # v + 5 = a (retour au début)
    "w": "b",  # w + 5 = b
    "x": "c",  # x + 5 = c
    "y": "d",  # y + 5 = d
    "z": "e",  # z + 5 = e
    " ": " "   # espace reste espace
}


def convertChar_Ascii():
    asci_table = {}
    for i in range(256):
        asci_table[chr(i)] = i
    return asci_table

table_ascii = convertChar_Ascii()

def search_ascii(char):
    for key,value in table_ascii.items():
        if char == key:
            return int(value)

def ascii_binaire(n):
    if not 0 <= n <= 255:
        return None  
    
    binaire = ""
    for i in range(7, -1, -1):
        if n & (1 << i):
            binaire += '1'
        else:
            binaire += '0'
    return binaire

def ascii_hexa(n):
    chiffres = "0123456789ABCDEF"
    result = ''
    while n > 0:
        reste = n%16
        result = chiffres[reste] + result
        n = n//16
    return result

def char_to_dic(char):
    for key,value in DIC.items():
        if char == key:
            return value
    
def calcul_checkSum(message):
    total = 0
    for char in message.lower():
        ascii_code = search_ascii(char)
        total += ascii_code
    total = total % 256
    return total

def convertir_message(message):
    new_mess = ""
    for char in message.lower():
        for key,value in DIC.items():
            if char == key:
                new_mess += value
        ascii_code = search_ascii(char)
        binaire_code = ascii_binaire(ascii_code)
        hexa_code = ascii_hexa(ascii_code)
        TABLE.append([char,ascii_code,binaire_code,hexa_code])
    return new_mess
        
def decode_message(message):
    new_mess = ""
    for char in message:
        for key,value in DIC.items():
            if char == value:
                new_mess += key
        ascii_code = search_ascii(char)
        binaire_code = ascii_binaire(ascii_code)
        hexa_code = ascii_hexa(ascii_code)
        TABLE.append([char,ascii_code,binaire_code,hexa_code])
    return new_mess


def ascii_message(message):
    ascii_mes = ""
    for char in message.lower():
        ascii_code = search_ascii(char)
        ascii_mes += str(ascii_code)
    return ascii_mes
        
def message_binaire(message):
    binnaire = ''
    for char in message.lower():
        ascii_code = search_ascii(char)
        char_bin = ascii_binaire(ascii_code)
        binnaire += char_bin
    return binnaire
    
def message_hexa(message):
    hexa = ""
    for char in message.lower():
        ascii_code = search_ascii(char)
        char_hex = ascii_hexa(ascii_code)
        hexa += char_hex
    return hexa

def get_message():
    message = input("Veuillez saisir votre message : ")
    return message

def show_table(TABLE):
    for l in TABLE:
        print(l)

def welcome():
    print('''██████   ██████                                                                                                   █████                   
▒▒██████ ██████                                                                                                   ▒▒███                    
 ▒███▒█████▒███   ██████   █████   █████   ██████    ███████  ██████      ██████  ████████    ██████   ██████   ███████   ██████  ████████ 
 ▒███▒▒███ ▒███  ███▒▒███ ███▒▒   ███▒▒   ▒▒▒▒▒███  ███▒▒███ ███▒▒███    ███▒▒███▒▒███▒▒███  ███▒▒███ ███▒▒███ ███▒▒███  ███▒▒███▒▒███▒▒███
 ▒███ ▒▒▒  ▒███ ▒███████ ▒▒█████ ▒▒█████   ███████ ▒███ ▒███▒███████    ▒███████  ▒███ ▒███ ▒███ ▒▒▒ ▒███ ▒███▒███ ▒███ ▒███████  ▒███ ▒▒▒ 
 ▒███      ▒███ ▒███▒▒▒   ▒▒▒▒███ ▒▒▒▒███ ███▒▒███ ▒███ ▒███▒███▒▒▒     ▒███▒▒▒   ▒███ ▒███ ▒███  ███▒███ ▒███▒███ ▒███ ▒███▒▒▒   ▒███     
 █████     █████▒▒██████  ██████  ██████ ▒▒████████▒▒███████▒▒██████    ▒▒██████  ████ █████▒▒██████ ▒▒██████ ▒▒████████▒▒██████  █████    
▒▒▒▒▒     ▒▒▒▒▒  ▒▒▒▒▒▒  ▒▒▒▒▒▒  ▒▒▒▒▒▒   ▒▒▒▒▒▒▒▒  ▒▒▒▒▒███ ▒▒▒▒▒▒      ▒▒▒▒▒▒  ▒▒▒▒ ▒▒▒▒▒  ▒▒▒▒▒▒   ▒▒▒▒▒▒   ▒▒▒▒▒▒▒▒  ▒▒▒▒▒▒  ▒▒▒▒▒     
                                                    ███ ▒███                                                                               
                                                   ▒▒██████                                                                                
                                                    ▒▒▒▒▒▒                                                                                 ''')






def menu():

        print()
        print("1-Encoder avec dictionnaire interne")
        print("2-Encoder en ASCII")
        print("3-Encoder en binaire")
        print("4-Encoder en Hexa")
        print("5-Demander check_sum")
        print("6-Quitter")
        print("7-Voir table conversion ")
        print()
        choix = int(input("Veuillez choisir l'option voulue (1-7) : "))
        if 0<choix<8:
            return choix
        
        
def main():
    welcome()
    flag =True
    while flag:
        choix = menu()
        if choix:
            if choix == 1:
                message = get_message()
                new_message = convertir_message(message=message)
                print(f"Votre message codé : {new_message}")
            if choix == 2:
                message = get_message()
                new_message = ascii_message(message=message)
                print(f"Votre message en ASCII : {new_message}")
            if choix == 3:
                message = get_message()
                message_bin = message_binaire(message)
                print(f"Votre message en binaire : {message_bin}")
            
            if choix == 4:
                message = get_message()
                message_hex = message_hexa(message)
                print(f"Votre message en binaire : {message_hex}")
            
            if choix == 5:
                message = get_message()
                check_sum = calcul_checkSum(message=message)
                print(f"Votre check Sum : {check_sum}")
            
            if choix == 6:
                exit()
                
            if choix == 7:
                print(show_table(TABLE))


            

        
        
    
if __name__=="__main__":
    main()
    