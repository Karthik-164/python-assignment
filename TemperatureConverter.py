# Q7: Temperature Converter

while True:
    print("\n1.C->F 2.F->C 3.C->K 4.K->C 5.F->K 6.K->F 7.Exit")
    choice = input("Enter choice: ")

    if choice == '7':
        break

    temp = float(input("Enter temperature: "))

    if choice == '1':
        print((temp*9/5)+32)
    elif choice == '2':
        print((temp-32)*5/9)
    elif choice == '3':
        print(temp+273.15)
    elif choice == '4':
        print(temp-273.15)
    elif choice == '5':
        print((temp-32)*5/9+273.15)
    elif choice == '6':
        print((temp-273.15)*9/5+32)