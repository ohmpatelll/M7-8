#Problem 2 
# Allow the user to enter a start, stop, and increment value.
# A while loop then displays all numbers from start to stop using the given value.

start = int(input("Enter start value: "))
stop = int(input("Enter stop value: "))
increment = int(input("Enter increment value: "))

current = start 

while current <= stop:
    print(current)
    current += increment 
