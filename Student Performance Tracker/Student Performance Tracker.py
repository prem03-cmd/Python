import json, os

class Student:
    def __init__(self, name, roll, grades=None):
        self.name = name
        self.roll = roll
        self.grades = grades if grades else {}

def save(students):
    with open('students.json', 'w') as f:
        json.dump([{**s.__dict__} for s in students], f)

def load():
    if os.path.exists('students.json'):
        return [Student(**d) for d in json.load(open('students.json'))]
    return []

students = load()

def find(roll):
    return next((s for s in students if s.roll == roll), None)

def show(s):
    if not s.grades:
        grades_str, topper, avg = "None", "-", 0
    else:
        grades_str = ', '.join([f"{k}: {v}" for k, v in s.grades.items()])
        topper = max(s.grades, key=s.grades.get)
        avg = sum(s.grades.values()) / len(s.grades)
    print(f"👤 {s.name} ({s.roll})\n   📚 Grades: [{grades_str}]\n   ⭐ Avg: {avg:.2f} | 🏆 Top Subject: {topper}")

while True:
    print("\n📋 Menu:")
    print("1. ➕ Add Student")
    print("2. ✏️ Add/Edit Grade")
    print("3. 🔍 View Student")
    print("4. 📝 List All Students")
    print("5. ⚙️ Edit Student Info")
    print("6. 🏅 Find Topper by Subject")
    print("7. 📊 Class Average in Subject")
    print("8. 🔎 Search Students by Name")
    print("9. 🚪 Exit")
    
    choice = input("Choose: ")
    
    if choice == '1':
        name = input("Enter Name: ")
        roll = input("Enter Roll#: ")
        if find(roll):
            print("⚠️ Roll number exists! Try again.")
            continue
        students.append(Student(name, roll))
        print("✅ Student added!")
    elif choice == '2':
        roll = input("Enter Roll#: ")
        student = find(roll)
        if not student:
            print("❌ Student not found!")
            continue
        subject = input("Subject: ")
        try:
            grade = int(input("Grade (0-100): "))
            if 0 <= grade <= 100:
                student.grades[subject] = grade
                print("✅ Grade added/updated!")
            else:
                print("⚠️ Grade must be between 0 and 100!")
        except ValueError:
            print("⚠️ Invalid grade input!")
    elif choice == '3':
        roll = input("Enter Roll#: ")
        student = find(roll)
        if student:
            show(student)
        else:
            print("❌ Student not found!")
    elif choice == '4':
        if not students:
            print("📭 No students found.")
        for s in students:
            show(s)
    elif choice == '5':
        roll = input("Enter Roll#: ")
        student = find(roll)
        if not student:
            print("❌ Student not found!")
            continue
        new_name = input("New Name (leave blank to keep): ")
        new_roll = input("New Roll# (leave blank to keep): ")
        if new_roll and find(new_roll) and new_roll != student.roll:
            print("⚠️ New roll number already exists!")
            continue
        student.name = new_name or student.name
        student.roll = new_roll or student.roll
        print("✅ Student info updated!")
    elif choice == '6':
        subject = input("Subject: ")
        filtered = [s for s in students if subject in s.grades]
        if filtered:
            topper = max(filtered, key=lambda x: x.grades[subject])
            print(f"🏆 Topper in {subject}: {topper.name} with {topper.grades[subject]}")
        else:
            print(f"⚠️ No grades found for {subject}.")
    elif choice == '7':
        subject = input("Subject: ")
        grades_list = [s.grades[subject] for s in students if subject in s.grades]
        if grades_list:
            avg_grade = sum(grades_list) / len(grades_list)
            print(f"📊 Class average in {subject}: {avg_grade:.2f}")
        else:
            print(f"⚠️ No grades found for {subject}.")
    elif choice == '8':
        query = input("Search Name: ").lower()
        found_students = [s for s in students if query in s.name.lower()]
        if found_students:
            for s in found_students:
                show(s)
        else:
            print("🔍 No students matched your search.")
    elif choice == '9':
        save(students)
        print("👋 Goodbye!")
        break
    else:
        print("❌ Invalid option! Please try again.")
