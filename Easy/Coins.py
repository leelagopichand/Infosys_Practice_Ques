"""Sum the coin values weighted by powers of two, modulo 1,000,000,007.

Sample input (values are defined in the program): A = [3, 1, 1], B = [1, 2, 3]
Sample output: 18
Time: O(n); space: O(1)
"""


def main():
    values = [3, 1, 1]
    powers = [1, 2, 3]
    modulus = 1_000_000_007

    total = 0
    for value, power in zip(values, powers):
        total = (total + value * (1 << power) % modulus) % modulus
    print(total)


if __name__ == "__main__":
    main()
