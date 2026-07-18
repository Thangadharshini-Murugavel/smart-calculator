def addition(num1, num2):
        print(f"The sum of {num1} and {num2} is  🔥 {num1+num2} 🔥")

def subtraction(num1, num2):
        print(f"The difference of {num1} and {num2} is 🔥 {num1-num2} 🔥")

def multiplication(num1, num2):
        print(f"The product of {num1} and {num2} is 🔥 {num1 * num2} 🔥")

def division(num1, num2):
        if num2 == 0:
                print("❌ CANNOT DIVIDE BY ZERO")
        else:
              print(f"The quotient of {num1} and {num2} is 🔥 {num1/num2} 🔥")

print("=" * 30)
print("SMART CALCULATOR")
print("=" * 30)
print("WELCOME TO PROJECT1 🚀🔥")

while True:
    print("❤️  select 1 for ADDITION")
    print("❤️  select 2 for SUBTRACTION")
    print("❤️  select 3 for MULTIPLICATION")
    print("❤️  select 4 for DIVISION")
    print("❤️  select 5 for exit")
    choice = input("💛  choose 1 to 5:")
    while choice not in ["1", "2", "3", "4", "5"]:
        print("❌INVALID CHOICE enter again!!!")
        choice = input("💛  choose 1 to 5:")
    if choice == "5":     
        print("Thanks 💌 for using smart calculator!!!!")
        break

    num1 = float(input("Enter the First number:"))
    num2 = float(input("Enter the Second number:"))

    
    if choice == "1":
          addition(num1, num2)
              
    elif choice == "2":
          subtraction(num1, num2)  
            
    elif choice == "3":
          multiplication(num1, num2)   
       
    elif choice == "4":
          division(num1, num2)
                




