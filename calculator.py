print("="*30)
print("SMART CALCULATOR")
print("="*30)
print("WELCOME TO PROJECT1 🚀🔥")

print("❤️  select 1 for ADDITION")
print("❤️  select 2 for SUBTRACION")
print("❤️  select 3 for MULTIPLICATION")
print("❤️  select 4 for DIVISION")

choice = input("💛  choose 1 to 4:")
while choice not in ["1","2","3","4"]:
    print("❌INVALID CHOICE enter again!!!")
    choice = input("💛  choose 1 to 4:")

num1 = float(input("Enter the First number:"))
num2 = float(input("Enter the Second number:"))

if choice == "1":
    print(f"The sum of {num1} and {num2} is  🔥 {num1+num2} 🔥")
elif choice == "2":
    print(f"The difference of {num1} and {num2} is 🔥 {num1-num2} 🔥")
elif choice == "3":
    print(f"The product of {num1} and {num2} is 🔥 {num1 * num2} 🔥")
elif choice == "4":
    if num2 == 0:
        print("❌ CANNOT DIVIDED BY ZERO")
    else:
        print(f"The quotient of {num1} and {num2} is 🔥 {num1/num2} 🔥")




