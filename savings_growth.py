def recursive_growth(first, second, n):
    if n == 1:
        return first, 1
    elif n == 2:
        return second, 1
    else:
        value1, calls1 = recursive_growth(first, second, n - 1)
        value2, calls2 = recursive_growth(first, second, n - 2)

        value = value1 + value2
        calls = calls1 + calls2 + 1

        return value, calls


def iterative_growth(first, second, n):
    sequence = [first]

    if n >= 2:
        sequence.append(second)

    updates = 0

    for i in range(2, n):
        next_value = sequence[i - 1] + sequence[i - 2]
        sequence.append(next_value)
        updates = updates + 1

    return sequence, updates


print("SAVINGS GROWTH AND FIBONACCI COMPARISON")

first = int(input("Enter first value: "))
second = int(input("Enter second value: "))

month = input("Enter month number: ")

if month.isdigit():
    n = int(month)

    if n <= 0:
        print("Invalid month number")
    else:
        recursive_result, calls = recursive_growth(first, second, n)

        sequence, updates = iterative_growth(first, second, n)

        print("\n--- RESULTS ---")
        print("Sequence:", sequence)
        print("Recursive nth value:", recursive_result)
        print("Iterative nth value:", sequence[n - 1])

        print("\n--- PERFORMANCE COMPARISON ---")
        print("Recursive function calls:", calls)
        print("Iterative updates:", updates)

        print("\nBoth methods agree:",
              recursive_result == sequence[n - 1])

else:
    print("Invalid month number. Enter a positive integer.")
