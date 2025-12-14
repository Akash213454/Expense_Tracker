print("Description - this is the Smart Expense Tracker .\n" \
"1. You enter your Monthly Salary\n " \
"2. All the expenses of the Month \n" \
"3. It gives you the full summary of your Expenses and left out salary over the month\n\n")
print("===============Expense Tracker===============")
total_Salary = int(input("Enter your monthly salary : "))
Expenses = []
amount = []
allExpenses = {}
total_Expense = 0
m = 0
mx_Exp = ""

user = int(input("How much expenses you have in this month : "))
while user>0:
    exp = input("Enter your Expense: ")
    amt = int(input(f"Enter the Amount of {exp} : "))
    Expenses.append(exp)
    amount.append(amt)
    user -= 1
print("\n")
print("===============SUMMARY===============")

for i in range(len(Expenses)):
    total_Expense += amount[i]
    allExpenses[Expenses[i]]=amount[i]
    if m<amount[i]:
        m = amount[i]
        mx_Exp = Expenses[i]

for exp, amt in allExpenses.items():
    print(exp.ljust(20), ":", str(amt).rjust(6))

print("======================================")

print("Total Salary".ljust(22), ":", str(total_Salary).rjust(6))
print("Total Expense".ljust(22), ":", str(total_Expense).rjust(6))
print("Maximum Expense".ljust(22), ":", mx_Exp, ":", m)
print("Left Amount".ljust(22), ":", str(total_Salary-total_Expense).rjust(6))
