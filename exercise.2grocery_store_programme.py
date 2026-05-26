#exercise 2: shopping cart program(this is where 'import datetime' is needed)
from datetime import date

items = {
"food": 12,
"snacks": 5,
"clothes": 25,
"tea": 7,
"phone": 1000,
"toy": 25,
"soap": 3,
"toiletry set":100,
"fragrance": 45
}

print()
for key, value in items.items():
    print("~",key, " ~price: $",value)
    
while True:  
    print()
    user_selection = input("•Please pick an item: ").lower() 
    
    if user_selection in items:
        print(f"•You selected {user_selection} ,which costs ${items[user_selection]}")
        break
    else:
        print('Select valid option')
        
while True:  
     try:    
         print()
         quantity = int(input("•How many please?: "))
         
         if quantity <= 0:
             print("•Enter Actual Quantity ")
         else:
             break
     except ValueError:
         print("•Enough joking, enter desired quantity")
         
total = items[user_selection] * quantity
print()
print(f"~Ok, your total's ${total}")
         
while True:
    yes_options = {"yes","yea", "yeah", "yah", "ye", "yess", "yeahh", "ok", "okay", "k", "fine", "maybe", "yep", "sure"}
    no_options = ["no", "n", "nah", "nope", "neh"]

    print()
    confirm = input("~~Would you like to purchase this?: ").lower().strip()

    print()
    if confirm in yes_options:
        print(f'~Purchase confirmed on: {date.today()}')
        print('•Thanks for your purchase <3')
        break
    elif confirm in no_options:
        print("~Purchase Cancelled")
        break
    else:
        print('Enter Valid Choice')     


print("\n~~~~~~~ USER SUGGESTIONS ~~~~~~~")

while True:
    try:
        suggestions = input("/n--Would you like to add any other item?(if yes type in the item, else type no): ").strip()
        
        if suggestions.lower() == "no":
            exit()
            
        elif suggestions.lower() == "yes":
            print("Enter item not yes")
            
        else:
            break
            
    except ValueError:
        print('Enter an actual item')
        
while True:
    try:        
        price = int(input("~~Enter suggested price(may not be the same after suggestion taken): ").strip())
        break
    except ValueError:
        print("Enter PRICE!")

items[suggestions] = price                    

for k, v in items.items():
    print(f"...{k} : ${v}")
        
