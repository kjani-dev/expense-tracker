expenses = []
costs = []
print("Welcome to Expense Tracker")
while True:
    expense = input("Enter an expense: ")
    if expense == "done" :
        print("CLosing Expense Tracker...")
        break
    elif expense == "list":
        for item in expenses:
            print(item)
    elif expense == "total":
        total = sum(costs)
        print("The total cost of your expenses is: " + str(total))
    else:
        cost = input("Enter the cost of the expense:")
        expenses.append(expense)
        cost = cost.replace("$", "")
    try:
        costs.append(float(cost))
    except ValueError:
        print("Invalid amount. Please enter a valid number.")
        expenses.pop()
       