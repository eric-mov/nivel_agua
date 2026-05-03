from colorama import Fore, Style
dict_niveis = {"nivel_1": "muito_baixo", 
               "nivel_2": "baixo", 
               "nivel_3": "medio", 
               "nivel_4": "alto", 
               "nivel_5": "muito alto"}

def nivel_agua(nivel):
    if nivel == "nivel_1":
        print(Fore.RED + "Nível de água muito baixo (CRÍTICO)." + Style.RESET_ALL)
    elif nivel == "nivel_2":
        print(Fore.YELLOW + "Nível de água baixo." + Style.RESET_ALL)
    elif nivel == "nivel_3":
        print(Fore.GREEN + "Nível de água médio." + Style.RESET_ALL)
    elif nivel == "nivel_4":
        print(Fore.CYAN + "Nível de água alto." + Style.RESET_ALL)
    elif nivel == "nivel_5":
        print(Fore.BLUE + "Nível de água muito alto (CRÍTICO)." + Style.RESET_ALL)
    else:
        print("Nível não analisado.")

nivel_agua("nivel_3")