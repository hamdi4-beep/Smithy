def calculate_tip():
    total = float(input("Please input the total cost: "))
    percentage = int(input("How much do you want to tip? "))
    tip = (total * percentage)/100
    print(f"Your tip should be {tip}")

calculate_tip()