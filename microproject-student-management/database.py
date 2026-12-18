import csv
import os
import sqlite3

class StudentDatabase:
    def __init__(self, db_name="students.db"):
        db_path = os.path.join(os.path.dirname(__file__), db_name)
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                roll_no TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                branch TEXT NOT NULL,
                semester INTEGER NOT NULL,
                marks REAL NOT NULL
            )
            """
        )
        self.conn.commit()

    def add_student(self, roll_no, name, branch, semester, marks):
        self.cursor.execute(
            "INSERT INTO students (roll_no, name, branch, semester, marks) VALUES (?, ?, ?, ?, ?)",
            (roll_no, name, branch, semester, marks)
        )
        self.conn.commit()

    def get_all_students(self):
        self.cursor.execute("SELECT roll_no, name, branch, semester, marks FROM students ORDER BY roll_no")
        return self.cursor.fetchall()

    def search_students(self, keyword):
        pattern = f"%{keyword}%"
        self.cursor.execute(
            "SELECT roll_no, name, branch, semester, marks FROM students WHERE roll_no LIKE ? OR name LIKE ? OR branch LIKE ? ORDER BY roll_no",
            (pattern, pattern, pattern)
        )
        return self.cursor.fetchall()

    def update_student(self, roll_no, name, branch, semester, marks):
        self.cursor.execute(
            "UPDATE students SET name = ?, branch = ?, semester = ?, marks = ? WHERE roll_no = ?",
            (name, branch, semester, marks, roll_no)
        )
        self.conn.commit()
        return self.cursor.rowcount

    def delete_student(self, roll_no):
        self.cursor.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))
        self.conn.commit()
        return self.cursor.rowcount

    def export_csv(self, filepath):
        rows = self.get_all_students()
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Roll No", "Name", "Branch", "Semester", "Marks"])
            writer.writerows(rows)
        return len(rows)

    def close(self):
        self.conn.close()
