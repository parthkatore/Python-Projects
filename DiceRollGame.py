import random
while True:
    choice =input("rolle the dice y/n: ").lower()
    if choice == 'y':
        no1=random.randint(1,6)   
        no2=random.randint(1,6)  
        print(f"({no1},{no2})")
    elif choice == 'n':
        print("exit")
        break
    else:
        print("invalid number")