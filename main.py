
student_profile = ("aarav", "Grade 6", "Section A", 6)
print("Student Profile:", student_profile)
student_name = student_profile[0]
grade = student_profile[1]
section = student_profile[2]
total_subjects = student_profile[3]
print("\n--- Student Details ---")
print("Student Name:", student_name)
print("Grade:", grade)
print("Section:", section)
print("Total Subjects:", total_subjects)
print("First two details:", student_profile[0:2])
monday_subjects = {"Math", "Science", "English", "Computer", "Art"}
tuesday_subjects = {"Math", "History", "English", "Sports", "Music"}
print(" Initial Schedules ")
print("Monday Subjects:", monday_subjects)
print("Tuesday Subjects:", tuesday_subjects)
monday_subjects.add("Library")
monday_subjects.discard("Art")
tuesday_subjects.add("Computer")
tuesday_subjects.discard("Music")
print("new schedule")
print("Updated Monday Subjects:", monday_subjects)
print("Updated Tuesday Subjects:", tuesday_subjects)