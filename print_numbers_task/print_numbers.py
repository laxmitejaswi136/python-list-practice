def print_numbers(n):
    i = 1
    while i <= n:
        print(i)
        i += 1


def main():
    try:
        n = int(input("Enter a positive integer: "))

        if n <= 0:
            print("Error: Please enter a positive integer.")
        else:
            print("Numbers from 1 to", n)
            print_numbers(n)

    except ValueError:
        print("Error: Please enter an integer only.")


main()