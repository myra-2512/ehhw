try:
    n=int(input("Enter your age:"))
    if n%2==0:
        print("Your age is even")
    else:
        print("Your age is odd")
except ValueError:
    print("Invalid input")

