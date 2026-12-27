number1= int(input("enter the number:-"))
number2= int(input("enter the number:-"))
print("1. add the number")
print("2. subtract the number")
print("3. multiply the number")
print("4. devide the number")
print("5. modulaus")
choice= int(input("enter the operation:-"))
if choice == 1:
    result= number1+number2
    print(result)
elif choice==2:
    result= number1-number2
    print(result)
elif choice==3:
    result= number1*number2
    print(result)
elif choice==4:
    result= number1/number2
    print(result)
elif choice==5:
    result= number1%number2
    print(result)
