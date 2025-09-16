def main():
    # task 1.1
    num = int(input("enter a number: "))
    if num > 7:
        print("hello")
    else:
        print(f"{num} is not greater than 7")
    
    # task 1.2
    name = input("enter a name: ")
    if name == "John":
        print("Hello John")
    else:
        print("There is no such name")

    # task 1.3
    nums = list(map(int, input("enter a list of numbers: ").split()))
    print("numbers divisible by 3:")
    for n in nums:
        if n % 3 == 0:
            print(f"{n} is divisible by 3")

if __name__ == "__main__":
    main()