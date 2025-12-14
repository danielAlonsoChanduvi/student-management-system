from student_manager import StudentManager

def clear_screen():
    """Clear the terminal screen."""
    print("\n" * 3) # simple alternative to clean screen

def print_menu():
    """Print the main menu"""
    print("=" * 50)
    print("STUDENT MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Add student")
    print("2. Remove student")
    print("3. Edit student")
    print("4. List all student")
    print("5. Find student by dni")
    print("6. Find studnets by lastname")
    print("7. Exit")
    print("=" * 50)

def get_valid_input(prompt, input_type=str, allow_empty=False):
    while True:
        try:
            value = input(prompt).strip()
            if not value and not allow_empty:
                print("This field cannot be empty")
                continue
            if input_type == int:
                return int(value)
            elif input_type == str:
                return value
        except ValueError:
            print(f"Pleaxse enter a valid {input_type.__name__}!")

def main():
    """Main applicaition function"""
    manager = StudentManager()

    manager.add_student("12345678A", "Garcia", "Juan", 20)
    manager.add_student("87654321B","Lóopez", "María",22)
    manager.add_student("11223344C", "Martinez", "Carlos", 19)

    while True:
        clear_screen()
        print_menu()

        try:
            choice = get_valid_input("Select an option (1-7): ", int)
            
            if choice == 1: #Add student
                clear_screen()
                print("➕ ADD NEW STUDENT")
                print("-"*30)
                dni = get_valid_input("DNI: ")
                lastname = get_valid_input("Lastname: ")
                name = get_valid_input("Name (optinal, press Enter to skip): ", allow_empty=True)
                
                if name:
                    age = get_valid_input("Age (optinal, press Enter to skip)", int, allow_empty=True)
                else:
                    age = None

                if age is not None:
                    manager.add_student(dni, lastname, name, age)
                else:
                    manager.add_student(dni, lastname, name)

                input("\nPress Enter to continue...") 
            
            elif choice == 2: # Remove student
                clear_screen()
                print("➖ REMOVE STUDENT")
                print("-"*30)

                dni = get_valid_input("Enter DNI to remove: ")
                manager.remove_student(dni)

                input("\nPress Enter to continue...")



            elif choice == 3: # Edit student
                clear_screen()
                print("EDIT STUDENT")
                print("-"*30)

                dni = get_valid_input("Enter student's DNI to edit: ")
                student = manager.find_student_by_dni(dni)

                if student:
                    print("\nCurrent information {student}")
                    print("\Enter new information (Press Enter to keep current): ")
                    new_lastname = get_valid_input(f"New lastname [{student.lastname}]: ", allow_empty=True)
                    new_name = get_valid_input(f"New name [{student.name or 'None'}]: ", allow_empty=True)

                    # Get new age
                    age_input = get_valid_input(f"New age [{student.age or 'None'}]: ", allow_empty=True)
                    new_age = int(age_input) if age_input and age_input.isdigit() else None

                    # Convert empty strings to None
                    new_lastname = new_lastname if new_lastname else None
                    new_name = new_name if new_name else None

                    manager.edit_student(dni, new_lastname, new_name, new_age)


                else:
                    print(f"❌ Student with DNI {dni} not found!")
                    
                
                input("\nPress Enter to continue...")


            elif choice == 4: # List all student
                clear_screen()
                manager.list_students()
                input("\Press enter to continue...")

            elif choice == 5: # Find by dni
                clear_screen()
                print("🔍 FIND STUDENT BY DNI")
                print("-" * 30)

                dni = get_valid_input("Enter DNI: ")
                student = manager.find_student_by_dni(dni)

                if student:
                    print(f"\n✅ Student found:")
                    print(f"   {student}")
                else:
                    print(f"\n❌ No student found with DNI {dni}")

                input("\nPress Enter to continue...")

            elif choice == 6: #  Find by lastname
                clear_screen()
                print("🔍 FIND STUDENTS BY LASTNAME")
                print("-"*30)

                lastname = get_valid_input("Enter lastname: ")
                students = manager.find_student_by_lastname(lastname)

                if students:
                    print(f"\n✅ Found {len(students)} student(s) with lastname '{lastname}':")

                    for i, student in enumerate(students, 1):
                        print(f" {i}. {student}")
                else:
                    print(f"\n❌ No students found with lastname '{lastname}'")

                input("\nPress Enter to continue...")

            elif choice == 7: # exit
                clear_screen()
                print("="*50)
                print("Thank you for using Student Management System!")
                print("="*50)
                break

            else : 
                print("Invalid option ! Please choice 1-7 .")
                input("\nPress enter to continue")
        
        except KeyboardInterrupt:
            print("\n\n👋 Program interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ An error occurred: {e}")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()


