def recursive_growth(first, second, n):
    if n == 1:
        return first
    elif n == 2:
        return second
    else:
        return recursive_growth(first, second, n - 1) + recursive_growth(first, second, n - 2)


print("SAVINGS GROWTH AND FIBONACCI COMPARISON")

first = int(input("Enter first value: "))
second = int(input("Enter second value: "))
n = int(input("Enter month number: "))

recursive_result = recursive_growth(first, second, n)
print("Recursive nth value:", recursive_result)
