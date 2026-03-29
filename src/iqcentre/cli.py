import argparse
from src.iqcentre.registration import register_student, list_students, register_lecturer, list_lecturers
from src.iqcentre.database import init_db

def main():
    parser = argparse.ArgumentParser(description="IQCentre Registration System")
    subparsers = parser.add_subparsers(dest="command")

    # init-db command
    subparsers.add_parser("init-db", help="Initialize the database")

    # register-student command
    student_parser = subparsers.add_parser("register-student", help="Register a new student")
    student_parser.add_argument("first_name", type=str, help="First Name")
    student_parser.add_argument("last_name", type=str, help="Last Name")
    student_parser.add_argument("email", type=str, help="Email")
    student_parser.add_argument("course", type=str, help="Course")

    # list-students command
    subparsers.add_parser("list-students", help="List all registered students")

    # register-lecturer command
    lecturer_parser = subparsers.add_parser("register-lecturer", help="Register a new lecturer")
    lecturer_parser.add_argument("first_name", type=str, help="First Name")
    lecturer_parser.add_argument("last_name", type=str, help="Last Name")
    lecturer_parser.add_argument("email", type=str, help="Email")
    lecturer_parser.add_argument("department", type=str, help="Department")

    # list-lecturers command
    subparsers.add_parser("list-lecturers", help="List all registered lecturers")

    args = parser.parse_args()

    if args.command == "init-db":
        init_db()
        print("Database initialized.")
    elif args.command == "register-student":
        success, message = register_student(args.first_name, args.last_name, args.email, args.course)
        print(message)
    elif args.command == "list-students":
        students = list_students()
        for s in students:
            print(f"ID: {s[0]}, Name: {s[1]} {s[2]}, Email: {s[3]}, Course: {s[4]}")
    elif args.command == "register-lecturer":
        success, message = register_lecturer(args.first_name, args.last_name, args.email, args.department)
        print(message)
    elif args.command == "list-lecturers":
        lecturers = list_lecturers()
        for l in lecturers:
            print(f"ID: {l[0]}, Name: {l[1]} {l[2]}, Email: {l[3]}, Department: {l[4]}")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
