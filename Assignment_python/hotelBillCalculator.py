def calculate_restaurant_bill(meal_cost):
    totalBillAmount =0
    print(f"Meal cost: {meal_cost}")
    serviceCharge = meal_cost*10 /100
    print(f"Service charges (10%): {serviceCharge}")
    meal_cost = meal_cost + serviceCharge
    print(f"Bill Amount after service charge: {meal_cost}")
    tax = meal_cost*5 / 100
    print(f"Tax (5%): {tax}")
    bill_tip = meal_cost*5/100
    print(f"Tip (5%): {bill_tip}")
    totalBillAmount = meal_cost + bill_tip + tax
    print(f"Total bill amount to be paid: {totalBillAmount}")

print("Welcome to Hero Restaurant");
input_amount = int(input("Enter the meal amount to calculate the total bill amount: "))
calculate_restaurant_bill(input_amount)