def main():
    # checks if number > 7
    num = float(input("Enter a number: "))
    try:
        if num > 7:
            print("Hello")
    except ValueError:
        print("Invalid input. Enter a number")

    # checks if name is John
    name = input("Enter a name: ")
    if name.strip().lower() == "john":
        # strip() removes whitespace from the beginning and end of the string
        # lower() converts the string to lowercase
        print("Hello John")
    else:
        print("There is no such name")

    # checks if array of numbers is divisible by 3
    try:
        raw_input = input("Enter a list of numbers: ").strip()
        if raw_input: # if the input is not empty
            nums = list(map(int, raw_input.split()))
            print("Numbers divisible by 3:")
            for n in nums:
                if n % 3 == 0:
                    print(f"{n} is divisible by 3")
        else:
            print("You didn't enter any numbers")
    except ValueError:
        print("Invalid input. Enter integers only")

if __name__ == "__main__":
    main()