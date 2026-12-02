def recursive_growth(first, second, n):
    if n == 1:
        return first
    elif n == 2:
        return second
    else:
        return recursive_growth(first, second, n - 1) + recursive_growth(first, second, n - 2)


def iterative_growth(first, second, n):
    sequence = [first]

    if n >= 2:
        sequence.append(second)

    return sequence


print("SAVINGS GROWTH AND FIBONACCI COMPARISON")

first = int(input("Enter first value: "))
second = int(input("Enter second value: "))
n = int(input("Enter month number: "))

recursive_result = recursive_growth(first, second, n)
sequence = iterative_growth(first, second, n)

print("Sequence:", sequence)
print("Recursive nth value:", recursive_result)
