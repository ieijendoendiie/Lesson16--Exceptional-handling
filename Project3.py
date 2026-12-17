slurp = False
while not slurp:
    try:
        n = int(input("Enter a number: "))
        while n%2==0:
            print("nice")
        slurp = True
    except ValueError as xp:
        print("Invalid as: ", xp)