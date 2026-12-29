#Student Record Management System

print("======== Student Record Manager ========")

students = []
print("1. Add student")
print("2. Edit student")
print("3. Display student")
print("4. Delete student")
print("5. Exit")

while True:
    action = input("Enter your preferred action (add/edit/display/delete/exit): ")
    action = action.strip()
    match action:
     case "add":
         name_student = input("Enter student name: ")
         name_student = name_student.capitalize()
         roll_student = int(input("Enter student roll no: "))
         marks_student = float(input("Enter student marks: "))
         students.append((name_student, roll_student, marks_student))
         print("Student Added Successfully")

     case "show" | "display":
      if students != [] :
         i = 1
         j = 1
         print("------ Registered Students ------")
         for student_element in students:
             print(f"{i}.",end=" ")
             i=i+1
             for student in student_element:
                 if j%3==0 :
                     print(student,end=" | ")
                     print()
                     j = j+1
                 else:
                     print(student,end=" | ")
                     j = j+1
      else:
          print("Student Records are Empty")
          print("Add student records using <add> action.....")

     case "delete":
         delete_student=int(input("Enter the position of student to delete: "))
         if 0 <= delete_student < len(students):
            students.pop(delete_student-1)
            print("Student Removed Successfully")
         else:
             print(f"{delete_student}th no. of student doesn't exist")

     case "edit":
         edit_student = int(input("Enter the number of student to edit: "))
         edit_student = edit_student-1
         edit_studentElement = input("Enter the editing parameter (name/roll/marks): ")
         edit_studentElement = edit_studentElement.strip()
         if edit_student < len(students) and edit_student>=0:
           match edit_studentElement:
             case "name":
                 new_name = input("Enter the new student name: ")
                 students[edit_student] = (new_name,students[edit_student][1],students[edit_student][2])
                 print("Student details edited successfully")
             case "roll" | "roll no.":
                 new_roll = int(input("Enter the new roll no: "))
                 students[edit_student] = (students[edit_student][0],new_roll,students[edit_student][2])
                 print("Student details edited successfully")
             case "marks":
                 new_marks = float(input("Enter the new marks: "))
                 students[edit_student] = (students[edit_student][0],students[edit_student][1],new_marks)
                 print("Student details edited successfully")
             case _:
                 print("Invalid editing parameter....")
         else:
             print(f"Student at {edit_student+1}th position doesn't exist")
     case "exit":
         print(f"Your record with {len(students)} students is saved successfully")
         break

     case _:
         print("Invalid User Action")
         print("Try Again......")

