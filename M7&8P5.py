# Problem 5 - Student Tuition Calculator
# Reads student last name, district code, and credits from a text file.
# Tuition is calculated using given cost per credit and 
# it then displays each record and outputs total tuition owed and student count.

# Open the file for reading
f = open("students.txt", "r")
total_tuition = 0.0
student_count = 0

#Read
last_name = str(f.readline().rstrip('\n'))

while last_name != "": 
    district_code = str(f.readline().rstrip('\n'))
    credits = int(f.readline())

    # Cost per credit based on district code
    if district_code == "I":
        cost_per_credit = 250.00
    else:
        cost_per_credit = 500.00

    # Calculate tuition for this student
    tuition = credits * cost_per_credit

    total_tuition = total_tuition + tuition
    student_count = student_count + 1

    # Display record for current student
    print("Name:", last_name)
    print("Credits:", credits)
    print("Tuition Owed: $", tuition)
    print()
    last_name = str(f.readline().rstrip('\n'))

f.close()

#Display totals
print("Total Tuition Owed: $", total_tuition)
print("Number of Students:", student_count)
