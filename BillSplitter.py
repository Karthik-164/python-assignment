# Q5: Bill Splitter

try:
    total_bill = float(input("Enter total bill: "))
    people = int(input("Number of people: "))
    tax_percent = float(input("Tax percentage: "))
    tip_percent = float(input("Tip percentage: "))

    tax_amount = total_bill * tax_percent / 100
    after_tax = total_bill + tax_amount
    tip_amount = after_tax * tip_percent / 100
    final_total = after_tax + tip_amount
    per_person = final_total / people

    print("\n=== BILL BREAKDOWN ===")
    print(f"Subtotal: ₹{total_bill:.2f}")
    print(f"Tax: ₹{tax_amount:.2f}")
    print(f"After tax: ₹{after_tax:.2f}")
    print(f"Tip: ₹{tip_amount:.2f}")
    print(f"Total: ₹{final_total:.2f}")
    print(f"Per person: ₹{per_person:.2f}")

except:
    print("Invalid input!")