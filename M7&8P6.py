# Problem 6 
# Prompts the user to decide whether to enter student data before the loop begins.
# Inside the loop, the user enters a last name and two exam scores to compute an average.
# The loop continues until the user chooses not to re-enter any data.

student_count = 0

# Prompt
response = input("Do you want to enter student data?: ")

while response == "Yes":
    # Collect student name and exam scores inside the loop
    last_name = input("Enter student last name: ")
    exam1 = float(input("Enter exam 1 score: "))
    exam2 = float(input("Enter exam 2 score: "))

    # Compute and display the average
    average = (exam1 + exam2) / 2
    student_count = student_count + 1
    print("Name:", last_name)
    print("Average Exam Score:", average)
    print()

    response = input("Do you want to enter another student?: ")

# Display total count
print("Total number of students entered:", student_count)
