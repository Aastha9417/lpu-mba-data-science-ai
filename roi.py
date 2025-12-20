# investment=float(input("Enter your investment amount: "))
# period=int(input("Enter your period: "))
# operating_cost=float(input("Enter your annual operating cost: "))
# expected_sales=float(input("Enter your expected sales: "))

# annual_profit=expected_sales-operating_cost
# total_profit=annual_profit*period
# roi=(total_profit-investment)/investment*100

# print(f"Annual Profit: {annual_profit:.2f}")
# print(f"Total Profit over{period}: {total_profit:.2f}")
# print(f"ROI: {roi:.2f}%")
investment = 500000      # example amount
period = 5               # years
operating_cost = 120000
expected_sales = 200000

annual_profit = expected_sales - operating_cost
total_profit = annual_profit * period
roi = (total_profit - investment) / investment * 100

print(f"Annual Profit: {annual_profit:.2f}")
print(f"Total Profit over {period} years: {total_profit:.2f}")
print(f"ROI: {roi:.2f}%")
