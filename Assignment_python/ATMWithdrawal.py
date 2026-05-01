def atm_withdrawal(withdrawal_amount):
    currentBalance = 5000
    if withdrawal_amount <= 0:
        print("Error: Withdrawal amount must be greater than 0")
        return False
    if withdrawal_amount % 500 !=0:
        print("Error: Withdrawal amount must be multiple of 500")
        return False
    if currentBalance < withdrawal_amount:
        print("Error: Insufficient balance. Available: " +str(currentBalance))
        return False
    remainingBalance = currentBalance-withdrawal_amount
    print("Withdrawal successful. Amount: "+str(withdrawal_amount))
    print("the remaining balance. Amount: "+ str(remainingBalance))
    return True

print("Welcome to Hero vired ATM , available amount in multiples of 500 only ");
input_amount = int(input("Enter the withdrawal amount in numbers: "))

withdrawal_status = atm_withdrawal(input_amount);
print("ATM Transaction status: " + str(withdrawal_status))