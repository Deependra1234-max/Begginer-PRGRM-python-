students= {}
current_student= None

def register():
    print("----------Student Registration----------")
    student_id=input("Enter Student Id: ")
    if student_id in students:
        print("Student Id Already Registered")
        return
    else:
        password=input("enter the password (password must contain 1.uppercase and 1.lowercase with combination of special characters: ").strip()
        name=input("Enter your full/name: ")
        roll_no=input("Student's Roll/no.: ")
        course=input("Enter Course You Are Enrolled: ")
        fathers_name=input("Enter fathers name: ")
        date_of_birth=input("Emter the DOB(DD/MM/YY): ")

        students[student_id]={
            'password':password,
            'name':name,
            'roll_no':roll_no,
            'course':course,
            'fathers_name':fathers_name,
            'date_of_birth':date_of_birth,
        }
        print(f"Registration successful for student_id: {student_id}")
        global current_student
        current_student = student_id

def login():
    print("---------Student Login-------------")
    student_id=input("Enter the student_id: ")
    password=input("Enter the password: ").strip()
    if student_id in students and students[student_id]['password'] == password :
        print(f"Login successful welcome, {students[student_id]['name']}.")
        global current_student
        current_student=student_id

    else:
        print("Invalid student id or password.")

def show_profile():
    global current_student
    if not current_student:
        print("please login first!")
        return
    student =students[current_student]
    print("---------student profile---------")
    print(f"Student ID: {current_student}")
    print(f"Name: {student['name']}")
    print(f"Roll No: {student['roll_no']}")
    print(f"Fathers Name: {student['fathers_name']}")
    print(f"Course: {student['course']}")

def update_profile():
    global current_student
    if not current_student:
        print("Please log in first!")
        return
    print(f"\n--- Update Profile for Student ID: {current_student} ---")
    field = input("Enter field to update (name/roll_no/course): ").strip().lower()
    if field in ['name', 'roll_no', 'course']:
        new_value = input(f"Enter new {field}: ").strip()
        students[current_student][field] = new_value
        print("Profile updated successfully!")
    else:
        print("Invalid field! Choose name, roll_no, or course.")

def logout():
    global current_student
    if current_student:
        print(f"Logged out from Student ID: {current_student}.")
        current_student = None
    else:
        print("No student logged in.")
def terminate():
    print("Exiting LNCT Student System. Goodbye!")
    exit()

def main():
    while True:  # Simple loop to avoid recursion issues; keeps it minimal
        print("\n" + "=" * 30)
        print("Welcome to LNCT Student System")
        status = f"Logged in as {current_student}" if current_student else "Not logged in"
        print(status)
        print('''
        Choose option:
        1. Registration
        2. Login
        3. Show Profile
        4. Update Profile
        5. Logout
        6. Main Menu (refresh)
        7. Exit
        Select option 1/2/3/4/5/6/7: ''', end='')
        response = input().strip()
        if response == '1':
            register()
        elif response == '2':
            login()
        elif response == '3':
            show_profile()
        elif response == '4':
            update_profile()
        elif response == '5':
            logout()
        elif response == '6':
            continue  # Refresh menu without recursion
        elif response == '7':
            terminate()
        else:
            print("Invalid Choice, Please select correct option")

main()






