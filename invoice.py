# Ask for hourly rate (convert to float).
rate = input("What is hourly rate? ")
# Ask for hours worked (convert to float).
hours_worked = float(input("What is the hours worked? "))
# Ask for discount percentage (convert to float)
discount_percentage = float(input("What is the discount percentage? "))
# Calculate gross pay:
gross_pay = float(rate) * float(hours_worked)
# Calculate discount amount:
discount_amount = gross_pay * (discount_percentage / 100)
# Calculate net total:
net_total = gross_pay - discount_amount
# Print: "Total to bill: $X", formatted with 2 decimal places and commas (:,.2f).
print(f"Total to bill: ${net_total:,.2f}")
