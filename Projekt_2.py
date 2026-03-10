'''
Projekt2.PY: Denna kod är en lista om användarens vänner och man kan lägga till, ändra 
eller ta bort namn från listan och stoppa programet när man vill

__author__  = "Anne Onym"
__version__ = "1.0.0"
__email__   = "namn.efternamn@elev.ga.ntig.se"
'''
#import os så jag kan rensa i början och senare i programet
import os
from bcolors import bcolors


# har def name() på saker så att jag slipper skriva samma kod flera gånger och/eller så att jag inte råka skriver fel när jag uprepar kod

# Denna def är för att ränsa skärmen efter en huvudhändelse i koden har körts så att det inte blir så mycket klutter i terminalen
def waiting():
    input(f"{bcolors.DEFAULT}Skriv vad som helst för att fortsätta: ")
    os.system("cls")

# denna def är till för att fortsätta programet istället för att man får error om användaren inte följer instruktionerna
def Whoopsies():
    print(f"{bcolors.RED}Du följde inte instruktionerna så programet fortsätter")


#denna def är för att printa ut alla användarens vänner i en lista eller taskigt/roligt påmmina att användaren inte har några vänner, 
# PS veldigt nöjd med denna print faktiskt jag tror nog det är en av dom bästa print(lista) jag gjort hitils
def print_friends():
    print(f"{bcolors.PURPLE}\n___ Dina vänner ___")
    if not friends:
        print("Du har ingen vännde din nörd!!")
    else:
        for i, name in enumerate(friends, start=1):
            
            print(f"{bcolors.DEFAULT}{i}. {name}")
    print(f"{bcolors.PURPLE}___________________")    
    
os.system("cls")
#berättar för användaren vad det är för program och några speciela inputs hen kan skriva
print(f""" 
      {bcolors.BLUE}Välkommen till vännerlistan!

      {bcolors.CYAN}Under Programets kan du skriva:
      {bcolors.PURPLE}W För att att visa listan
                {bcolors.RED}eller
      {bcolors.YELLOW}Q För att stoppa Programet

      """)

#självaste vänn-listan som kommer att updateras beroende på var användaren skriver när While-loopen körs
friends=[]


while True:
    waiting()
    #här väljer användaren om hen villj lägga till,ta bort,ändra på något i listan
    choice = input(f"{bcolors.BLUE}Vad vill du göra med listan?\n{bcolors.CYAN}1. lägga till ett namn?\n{bcolors.PURPLE}2. Ta bort ett namn?\n{bcolors.RED}3. Ändra på ett namn?\n\n\n\n {bcolors.YELLOW}Q = stänga av\n W = visa vänner\n")
    os.system("cls")
    #denna if gör att användaren kan lägga till ett namn om de skrev 1 ovan
    if choice == "1" or choice == "1.":
        try:
            friend = input(f"{bcolors.CYAN}Skriv namnet på vännen du vill lägga till: ").capitalize()
            friends.append(friend)
            os.system("cls")
        except:
            Whoopsies()
            continue

    #denna elif gör så att användaren kan ta bort ett friviligt namn till listan om de skrev 2 ovan
    elif choice == "2" or choice == "2.":
        friend_del = int(input(f"""{bcolors.PURPLE}
                               vilket namn vill du ta bort?
                               OBS!! skriv 1, 2, 3 osv och inte självaste namnet"""))
        try:
            friends.pop(friend_del - 1)
            os.system("cls")
        except:
            continue

    #denna elif gör så att användaren kan ändra på vilket namn de vill i listan om de valde 3 ovan
    elif choice == "3" or choice == "3.":
        try:
            print_friends()
            friends_change = int(input(f"{bcolors.RED}Vilket namn vill du ändra på?"))
            new_friend = input(f"{bcolors.GREEN}\nVad vill du att namnet ska ändras till? ").capitalize()
            friends[friends_change - 1] = new_friend
        except:
            Whoopsies()
            continue
    #om användaren skrev W ovan kommer listan printas ut
    elif choice == "W" or choice == "w":
        try:
            print_friends()
        except:
            Whoopsies()
            continue
    #Om användaren skrev Q ovan kommer programet stängas av
    elif choice == "Q" or choice == "q":
        print(f"{bcolors.YELLOW}stänger ner programet...")
        break
    #Om användaren inte följde några instuktioner kommer ingen av dem andra if/elif koderna att köras och då körs denna kod istället och så startas allt från början
    else:
        Whoopsies()
        continue