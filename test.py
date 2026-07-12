def is_even(n):
    return n % 2 == 0

for i in range(5):
    if is_even(i):
        print(f"{i} é par")
    else:
        print(f"{i} é ímpar")