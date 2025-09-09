import string

# 1. Find maximum of three numbers
def max_of_three(a, b, c):
    return max(a, b, c)

a = int(input("1. Enter first number: "))
b = int(input("1. Enter second number: "))
c = int(input("1. Enter third number: "))
print("Max of three:", max_of_three(a, b, c))


# 2. Sum all numbers in a list
def sum_list(numbers):
    return sum(numbers)

nums = list(map(int, input("2. Enter numbers separated by space: ").split()))
print("Sum of list:", sum_list(nums))


# 3. Reverse a string
def reverse_string(s):
    return s[::-1]

s = input("3. Enter a string to reverse: ")
print("Reversed string:", reverse_string(s))


# 4. Factorial of a number
def factorial(n):
    if n < 0:
        return None
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

n = int(input("4. Enter a number to compute factorial: "))
print("Factorial:", factorial(n))


# 5. Check if a number is prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

n = int(input("5. Enter a number to check prime: "))
print(f"{n} is prime? ->", is_prime(n))


# 6. Prime numbers
def primes_less_than_n(n):
    return [x for x in range(2, n) if is_prime(x)]

def first_n_primes(N):
    primes = []
    num = 2
    while len(primes) < N:
        if is_prime(num):
            primes.append(num)
        num += 1
    return primes

limit = int(input("6. Enter a number, list all primes less than it: "))
print("Primes less than", limit, ":", primes_less_than_n(limit))

N = int(input("6. Enter N to list first N primes: "))
print(f"First {N} primes:", first_n_primes(N))


# 7. Perfect numbers
def is_perfect(n):
    if n < 1:
        return False
    divisors = [i for i in range(1, n) if n % i == 0]
    return sum(divisors) == n

def perfect_numbers_less_than_1000():
    return [n for n in range(1, 1000) if is_perfect(n)]

n = int(input("7. Enter a number to check perfect: "))
print(f"{n} is perfect? ->", is_perfect(n))
print("Perfect numbers less than 1000:", perfect_numbers_less_than_1000())


# 8. Pangram check
def is_pangram(s):
    alphabet = set(string.ascii_lowercase)
    return alphabet <= set(s.lower())

text = input("8. Enter a sentence to check pangram: ")
print("Is pangram? ->", is_pangram(text))
