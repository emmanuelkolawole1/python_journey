# Ask the user for the total food bill
total_bill = input("What is the total bill? ")
# Ask for the tax percentage
task_percentage = input("What is the tax percentage? ")
# Ask for the number of people splitting the bill
split = input("How many people split bill? ")
# Calculate the total bill after adding the tax.
total_bill = float(total_bill) + (float(total_bill)
                                  * (float(task_percentage)/100))
print(total_bill)
# Calculate how much each person owes in 2 decimal place.
share = round(total_bill / int(split), 2)
print(f"Each person owes: {share:,}")
