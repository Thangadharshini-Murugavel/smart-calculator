def addition(num1, num2):
        return num1+num2
        
def subtraction(num1, num2):
        return num1-num2       

def multiplication(num1, num2):
        return num1*num2
        
def division(num1, num2):
        if num2 == 0:
                return None
        return num1/num2

def save_history(record):
    with open("history.txt", "a") as file:
        file.write(record + "\n")
              


print("=" * 30)
print("SMART CALCULATOR")
print("=" * 30)
print("WELCOME TO PROJECT1 🚀🔥")

history = []
while True:
    print("❤️  select 1 for ADDITION")
    print("❤️  select 2 for SUBTRACTION")
    print("❤️  select 3 for MULTIPLICATION")
    print("❤️  select 4 for DIVISION")
    print("❤️  select 5 for exit")
    print("❤️  Select 6 for HISTORY")
    print("❤️  Select 7 for CLEAR HISTORY")
    choice = input("💛  choose 1 to 6:")
    while choice not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("❌INVALID CHOICE enter again!!!")
        choice = input("💛  choose 1 to 6:")
    if choice == "5":     
        print("Thanks 💌 for using smart calculator!!!!")
        break
    
    if choice == "6":
        if len(history) == 0:
                print("📜 No calculations yet.")
        else:
                print("\n📜 CALCULATION HISTORY")
                print("-" * 30)
                for item in history:
                        print(item)
                print("-" * 30)
        continue
    
    if choice == "7":
        history.clear()
        print("🗑️  History cleared successfully!")
        continue
        

    try:
        num1 = float(input("Enter the First number: "))
        num2 = float(input("Enter the Second number: "))
    except ValueError:
        print("❌ Invalid input! Please enter numbers only.")
        continue

    
    if choice == "1":
          result = addition(num1, num2)
          print(f"The sum of {num1} and {num2} is  🔥 {result} 🔥")
          record = f"{num1} + {num2} = {result}"
          history.append(record)
          save_history(record)
              
    elif choice == "2":
          result = subtraction(num1, num2)
          print(f"The difference of {num1} and {num2} is 🔥 {result} 🔥")
          record = f"{num1} - {num2} = {result}"
          history.append(record)
          save_history(record) 
            
    elif choice == "3":
          result = multiplication(num1, num2)
          print(f"The product of {num1} and {num2} is 🔥 {result} 🔥")
          record = f"{num1} - {num2} = {result}"
          history.append(record)
          save_history(record)
          

       
    elif choice == "4":
          result = division(num1, num2)
          if result is None:
                print("❌cannot divide by zero")
          else:
                print(f"The quotient of {num1} and {num2} is 🔥 {result} 🔥")
                record = f"{num1} / {num2} = {result}"
                history.append(record)
                save_history(record)
    
    


                




