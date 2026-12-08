amount = int(input("Enter the amount: "))
rate_of_interest =int(input("Enter the rate of interest: "))
years = float(input("Enter the time: "))
simple_interest = amount * rate_of_interest * years / 100
print(f"Simple Interest is {simple_interest:.2f}")