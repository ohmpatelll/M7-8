# Problem 3 - Employee Bonus 
# Reads employee last names and salaries from a text file.
# Then determines each employee's bonus rate based on their salary tier and
# displays each record, then outputs the total bonuses paid out.

# Open the file for reading
f = open("employees.txt", "r")

total_bonuses = 0.0

#read file
last_name = str(f.readline().rstrip('\n'))

while last_name != "": 

    # Read the salary for this employee inside the loop
    salary = float(f.readline())

    # Determine bonus rate based on salary tier
    if salary >= 100000.00:
        bonus_rate = 0.20
    elif salary >= 50000.00:
        bonus_rate = 0.15
    else:
        bonus_rate = 0.10

    bonus = salary * bonus_rate

    # Calculate total bonuses
    total_bonuses = total_bonuses + bonus

    # Display record for current employee
    print("Last Name:", last_name)
    print("Salary: $", salary)
    print("Bonus: $", bonus)
    print()

    # Get next data line
    last_name = str(f.readline().rstrip('\n'))

f.close()

# Displays total bonuses paid out
print("Total Bonuses Paid Out: $", total_bonuses)
