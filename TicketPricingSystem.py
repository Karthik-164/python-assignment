# Q9: Ticket Pricing

age = int(input("Enter age: "))
day = input("Enter day: ").lower()
tickets = int(input("Number of tickets: "))

# base price
if age < 3:
    price = 0
elif age <= 12:
    price = 150
elif age <= 59:
    price = 300
else:
    price = 200

total = price * tickets

# discount
if day in ["friday","saturday","sunday"]:
    discount = total * 0.2
else:
    discount = 0

final = total - discount

print("Base:", total)
print("Discount:", discount)
print("Final:", final)