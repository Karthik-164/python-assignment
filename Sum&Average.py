# Q13 Sum and Average

n = int(input("How many numbers? "))

numbers = []
for i in range(n):
    numbers.append(float(input("Enter number: ")))

print("Sum:", sum(numbers))
print("Average:", sum(numbers)/n)
print("Max:", max(numbers))
print("Min:", min(numbers))