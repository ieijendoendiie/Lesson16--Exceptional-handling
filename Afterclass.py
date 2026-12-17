try:
    # Ask the user to enter their age and convert it to an integer
    age = int(input("Enter your age: "))

    # Check if the age is a realistic positive number
    if age < 0 or age > 150:
        raise ValueError("Age must be between 0 and 150.")

    print(f"Valid age entered: {age}")

    # Check if the age is even or odd
    if age % 2 == 0:
        print("Your age is an EVEN number.")
    else:
        print("Your age is an ODD number.")

except ValueError as e:
    # Handles non-number input (e.g., "abc" or "12.5") or out-of-range age
    print(f"Value Error: Invalid age entered! ({e})")

finally:
    print("Age check completed.")