# ==========================================
# CareerPilot - Student Profile Module
# Sprint 1
# ==========================================

# List to store all student profiles
students = []


def create_profile():
    """
    Create a new student profile. 
    """

    print("\n===== Create Student Profile =====")

    name = input("Enter Student Name   : ").strip()
    roll_no = input("Enter Roll Number    : ").strip()
    branch = input("Enter Branch         : ").strip()
    year = input("Enter Year           : ").strip()
    career_goal = input("Enter Career Goal   : ").strip()

    # Basic Validation
    if name == "":
        print("\nStudent name cannot be empty!")
        return

    # Create one student profile
    student = {
        "name": name,
        "roll_no": roll_no,
        "branch": branch,
        "year": year,
        "career_goal": career_goal
    }

    # Store inside the list
    students.append(student)

    print("\n✅ Student Profile Created Successfully!\n")


def view_profiles():
    """
    Display all student profiles.
    """

    print("\n===== Student Profiles =====")

    if len(students) == 0:
        print("No student profiles found.\n")
        return

    for index, student in enumerate(students, start=1):

        print(f"\nStudent {index}")

        print(f"Name          : {student['name']}")
        print(f"Roll Number   : {student['roll_no']}")
        print(f"Branch        : {student['branch']}")
        print(f"Year          : {student['year']}")
        print(f"Career Goal   : {student['career_goal']}")

    print()
 
def update_profile():
    """
    Update an existing student profile.
    """

    print("\n===== Update Student Profile =====")

    if len(students) == 0:
        print("No student profiles found to update.\n")
        return
    
    roll_no = input("Enter Roll Number of the student to update: ").strip()

    # Find the student profile by roll number
    for student in students:
        if student['roll_no'] == roll_no:
            print(f"\nUpdating profile for {student['name']} (Roll No: {roll_no})")

            # Get new details
            name = input("Enter New Name (leave blank to keep current): ").strip()
            branch = input("Enter New Branch (leave blank to keep current): ").strip()
            year = input("Enter New Year (leave blank to keep current): ").strip()
            career_goal = input("Enter New Career Goal (leave blank to keep current): ").strip()

            # Update details if provided
            if name:
                student['name'] = name
            if branch:
                student['branch'] = branch
            if year:
                student['year'] = year
            if career_goal:
                student['career_goal'] = career_goal

            print("\n✅ Student Profile Updated Successfully!\n")
            return

    print("\nStudent profile not found!\n")

def delete_profile():
    """
    Delete an existing student profile.
    """

    print("\n===== Delete Student Profile =====")

    if len(students) == 0:
        print("No student profiles found to delete.\n")
        return
    
    roll_no = input("Enter Roll Number of the student to delete: ").strip()

    # Find the student profile by roll number
    for index, student in enumerate(students):
        if student['roll_no'] == roll_no:
            print(f"\nDeleting profile for {student['name']} (Roll No: {roll_no})")
            confirmation = input("Are you sure you want to delete this profile? (y/n): ").strip().lower()
            if confirmation == 'y':
                del students[index]
                print("\n✅ Student Profile Deleted Successfully!\n")
            else:
                print("\nDeletion cancelled.\n")
            return

    print("\nStudent profile not found!\n")

# ===========================
# Main Menu
# ===========================

while True:

    print("=" * 40)
    print("        CareerPilot")
    print(" Student Profile Module")
    print("=" * 40)

    print("1. Create Student Profile")
    print("2. View Student Profiles")
    print("3. Update Student Profile")
    print("4. Delete Student Profile")
    print("5. Exit")

    choice = input("\nEnter your choice : ")

    if choice == "1":

        create_profile()

    elif choice == "2":

        view_profiles()

    elif choice == "3":

        update_profile()

    elif choice == "4":

        delete_profile()

    elif choice == "5":

        print("\nThank you for using CareerPilot.")
        break

    else:

        print("\nInvalid Choice! Please try again.\n")