# import_students_once.py
import csv
from accounts.models import Student

def safe_int(x, default=None):
    try:
        return int(x)
    except Exception:
        return default

def safe_float(x, default=0.0):
    try:
        return float(x)
    except Exception:
        return default

def run():
    created = 0
    updated = 0
    with open('students.csv', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            sid = safe_int(row.get("StudentID", ""), None)
            if sid is None:
                # skip invalid rows
                print("Skipping row with invalid StudentID:", row)
                continue

            defaults = {
                "Name": row.get("Name", "").strip(),
                "Email": row.get("Email", "").strip(),
                "RollNumber": row.get("RollNumber", "").strip(),
                "Role": row.get("Role", "").strip(),
                "Department": row.get("Department", "").strip(),
                "Year": safe_int(row.get("Year", ""), 0),
                "Sem1_GPA": safe_float(row.get("Sem1_GPA", 0.0)),
                "Sem2_GPA": safe_float(row.get("Sem2_GPA", 0.0)),
                "Sem3_GPA": safe_float(row.get("Sem3_GPA", 0.0)),
                "Sem4_GPA": safe_float(row.get("Sem4_GPA", 0.0)),
                "Model_Predicted_Sem4_GPA": safe_float(row.get("Model_Predicted_Sem4_GPA", 0.0)),
            }

            obj, was_created = Student.objects.update_or_create(
                StudentID=sid,
                defaults=defaults
            )
            if was_created:
                created += 1
            else:
                updated += 1

    print(f"Import finished. Created: {created}, Updated: {updated}")


if __name__ == "__main__":
    run() 