try:
    number1, num2 = eval(input("Enter number 1 and 2 with a comma between them"))
    total = number1/num2
    print("Result: ", total)
except ZeroDivisionError as ex:
    print(ex)
except SyntaxError as ex:
    print(ex)
else:
    print("No exceptions")
finally:
    print("It will run no matter what")