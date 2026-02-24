# Q12 Multiplication Table

num = int(input("Enter number: "))
rng = int(input("Enter range: "))

for i in range(1, rng+1):
    print(f"{num} x {i} = {num*i}")