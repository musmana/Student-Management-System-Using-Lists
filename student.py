# Initialize an empty list to store student names
students = []

# Function to add a new student
def add_student():
    name = input("Enter student name: ").strip().title()
    if name:
        if name not in students:
            students.append(name)
            print(f"✓ Student '{name}' added successfully!")
        else:
            print(f"⚠ Student '{name}' already exists in the system!")
    else:
        print("❌ Error: Student name cannot be empty!")

# Function to remove a student
def remove_student():
    if not students:
        print("❌ No students in the system to remove!")
        return
    
    display_students()
    name = input("Enter student name to remove: ").strip().title()
    
    if name in students:
        students.remove(name)
        print(f"✓ Student '{name}' removed successfully!")
    else:
        print(f"❌ Student '{name}' not found in the system!")

# Function to update a student's name
def update_student():
    if not students:
        print("❌ No students in the system to update!")
        return
    
    display_students()
    old_name = input("Enter current student name: ").strip().title()
    
    if old_name in students:
        new_name = input("Enter new student name: ").strip().title()
        if new_name:
            if new_name not in students:
                index = students.index(old_name)
                students[index] = new_name
                print(f"✓ Student '{old_name}' updated to '{new_name}' successfully!")
            else:
                print(f"⚠ Student '{new_name}' already exists in the system!")
        else:
            print("❌ Error: New student name cannot be empty!")
    else:
        print(f"❌ Student '{old_name}' not found in the system!")

# Function to display all students
def display_students():
    if not students:
        print("\n📚 No students in the system!")
        return
    
    print("\n" + "=" * 50)
    print("              STUDENT LIST")
    print("=" * 50)
    for index, student in enumerate(students, 1):
        print(f"{index:>2}. {student}")
    print("=" * 50)
    print(f"Total Students: {len(students)}")
    print("=" * 50)

# Function to search for a student
def search_student():
    if not students:
        print("❌ No students in the system to search!")
        return
    
    name = input("Enter student name to search: ").strip().title()
    
    if name in students:
        position = students.index(name) + 1
        print(f"✓ Student '{name}' found at position {position}!")
    else:
        print(f"❌ Student '{name}' not found in the system!")

# Function to clear all students
def clear_all_students():
    global students
    if not students:
        print("❌ No students in the system to clear!")
        return
    
    confirmation = input("⚠ Are you sure you want to clear ALL students? (y/n): ").lower()
    if confirmation == 'y':
        students.clear()
        print("✓ All students cleared from the system!")
    else:
        print("Operation cancelled.")

# Function to sort students alphabetically
def sort_students():
    if not students:
        print("❌ No students in the system to sort!")
        return
    
    students.sort()
    print("✓ Students sorted alphabetically!")
    display_students()

# Function to get student count
def student_count():
    print(f"\n📊 Total number of students: {len(students)}")

# Function to demonstrate list operations
def demonstrate_list_operations():
    print("\n" + "=" * 60)
    print("               LIST OPERATIONS DEMONSTRATION")
    print("=" * 60)
    
    if students:
        # List indexing
        print("1. LIST INDEXING:")
        print(f"   First student: {students[0]}")
        print(f"   Last student: {students[-1]}")
        
        # List slicing
        print("\n2. LIST SLICING:")
        if len(students) >= 3:
            print(f"   First 3 students: {students[:3]}")
            print(f"   Last 2 students: {students[-2:]}")
        
        # List methods
        print("\n3. LIST METHODS:")
        print(f"   Number of students: {len(students)}")
        sample_student = students[0] if students else "None"
        print(f"   Count of '{sample_student}': {students.count(sample_student)}")
        
        # List copying
        print("\n4. LIST COPYING:")
        students_copy = students.copy()
        print(f"   Copy of students list created with {len(students_copy)} students")
        
        # List reversal
        print("\n5. LIST REVERSAL:")
        reversed_students = students[::-1]
        print(f"   Reversed list: {reversed_students[:3]}..." if len(reversed_students) > 3 else f"   Reversed list: {reversed_students}")
    
    else:
        print("No students available to demonstrate operations.")
    
    print("=" * 60)

# Function to show system statistics
def show_statistics():
    print("\n" + "=" * 40)
    print("          SYSTEM STATISTICS")
    print("=" * 40)
    print(f"Total Students: {len(students)}")
    
    if students:
        print(f"First Student: {students[0]}")
        print(f"Last Student: {students[-1]}")
        print(f"Students (A-Z): {', '.join(sorted(students)[:5])}{'...' if len(students) > 5 else ''}")
    else:
        print("No student data available.")
    print("=" * 40)

# Main menu program
def main():
    print("=" * 70)
    print("            STUDENT MANAGEMENT SYSTEM")
    print("                  (Using Lists)")
    print("=" * 70)
    print("Welcome to the Student Management System!")
    print("Manage student records efficiently with this system.")
    
    while True:
        print("\n" + "=" * 60)
        print("                 MAIN MENU")
        print("=" * 60)
        print("1. Add New Student")
        print("2. Remove Student")
        print("3. Update Student Name")
        print("4. Display All Students")
        print("5. Search Student")
        print("6. Sort Students Alphabetically")
        print("7. Show Student Count")
        print("8. Clear All Students")
        print("9. Show System Statistics")
        print("10. Demonstrate List Operations")
        print("11. Exit System")
        print("=" * 60)
        
        try:
            choice = input("Enter your choice (1-11): ").strip()
            
            if choice == '1':
                add_student()
            elif choice == '2':
                remove_student()
            elif choice == '3':
                update_student()
            elif choice == '4':
                display_students()
            elif choice == '5':
                search_student()
            elif choice == '6':
                sort_students()
            elif choice == '7':
                student_count()
            elif choice == '8':
                clear_all_students()
            elif choice == '9':
                show_statistics()
            elif choice == '10':
                demonstrate_list_operations()
            elif choice == '11':
                print("\n" + "=" * 50)
                print("    Thank you for using Student Management System!")
                print(f"    Final student count: {len(students)}")
                if students:
                    print("    Students in system:")
                    for student in students[:5]:  # Show first 5 students
                        print(f"      - {student}")
                    if len(students) > 5:
                        print(f"      ... and {len(students) - 5} more")
                print("=" * 50)
                break
            else:
                print("❌ Invalid choice! Please enter a number between 1-11.")
                
        except ValueError:
            print("❌ Error: Please enter a valid number!")
        except KeyboardInterrupt:
            print("\n\n⚠ Program interrupted by user. Exiting...")
            break
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    main()