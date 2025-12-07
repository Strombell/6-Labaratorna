numbers = []

print("Введіть 5 чисел:")

for i in range(5):
    num = float(input(f"Число {i+1}: "))
    numbers.append(num)

minimum = min(numbers)

print(f"Найменше число: {minimum}")
