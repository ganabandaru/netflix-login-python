username = input("Enter username: ")
password = input("Enter your password: ")
age = int(input("Enter your age: "))
plan = input("Choose your plan (basic/premium/VIP): ")

# Login Check
if username == "Ganapathi" and password == "Gana@123":
    print("Login successful")
else:
    print("Invalid credentials")

# Age Category
if age < 13:
    category = "Kids"

elif age < 18:
    category = "Teen"

else:
    category = "Adult"

# Plan Validation
if plan not in ("basic", "premium", "VIP"):
    print("Invalid subscription, choose any one plan")

else:

    # HD Support
    if plan == "premium" or plan == "VIP":
        hd = "Yes"

    else:
        hd = "No"

    # Match Case
    match plan:

        case "basic":
            screens = 1
            price = 99

        case "premium":
            screens = 3
            price = 299

        case "VIP":
            screens = 5
            price = 499

    # Final Output
    print(f"Welcome {username}")
    print(f"Plan: {plan.upper()} | ₹{price}/month")
    print(f"Screens: {screens} | HD: {hd}")
    print(f"Content Category: {category}")