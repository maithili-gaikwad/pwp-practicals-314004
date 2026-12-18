import sqlite3
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from database import StudentDatabase

class StudentManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System (Python + Tkinter + SQLite)")
        self.root.geometry("820x520")
        self.db = StudentDatabase()

        self.roll_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.branch_var = tk.StringVar(value="CO")
        self.sem_var = tk.StringVar(value="4")
        self.marks_var = tk.StringVar()
        self.search_var = tk.StringVar()

        self.build_ui()
        self.load_students()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def build_ui(self):
        form_frame = ttk.LabelFrame(self.root, text="Student Record", padding=12)
        form_frame.pack(fill="x", padx=12, pady=8)

        ttk.Label(form_frame, text="Roll No:").grid(row=0, column=0, padx=6, pady=6, sticky="w")
        ttk.Entry(form_frame, textvariable=self.roll_var, width=16).grid(row=0, column=1, padx=6, pady=6)

        ttk.Label(form_frame, text="Full Name:").grid(row=0, column=2, padx=6, pady=6, sticky="w")
        ttk.Entry(form_frame, textvariable=self.name_var, width=26).grid(row=0, column=3, padx=6, pady=6)

        ttk.Label(form_frame, text="Branch:").grid(row=0, column=4, padx=6, pady=6, sticky="w")
        ttk.Combobox(
            form_frame,
            textvariable=self.branch_var,
            values=["CO", "IF", "AI", "DS", "ME", "CE"],
            state="readonly",
            width=10
        ).grid(row=0, column=5, padx=6, pady=6)

        ttk.Label(form_frame, text="Semester:").grid(row=1, column=0, padx=6, pady=6, sticky="w")
        ttk.Entry(form_frame, textvariable=self.sem_var, width=16).grid(row=1, column=1, padx=6, pady=6)

        ttk.Label(form_frame, text="Marks (%):").grid(row=1, column=2, padx=6, pady=6, sticky="w")
        ttk.Entry(form_frame, textvariable=self.marks_var, width=16).grid(row=1, column=3, padx=6, pady=6, sticky="w")

        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=2, column=0, columnspan=6, pady=8, sticky="w")
        ttk.Button(btn_frame, text="Add Student", command=self.add_student).pack(side="left", padx=4)
        ttk.Button(btn_frame, text="Update Student", command=self.update_student).pack(side="left", padx=4)
        ttk.Button(btn_frame, text="Delete Student", command=self.delete_student).pack(side="left", padx=4)
        ttk.Button(btn_frame, text="Clear Form", command=self.clear_form).pack(side="left", padx=4)
        ttk.Button(btn_frame, text="Export CSV", command=self.export_csv).pack(side="left", padx=4)

        search_frame = ttk.Frame(self.root, padding=(12, 0))
        search_frame.pack(fill="x")
        ttk.Label(search_frame, text="Search (Roll / Name / Branch):").pack(side="left", padx=4)
        ttk.Entry(search_frame, textvariable=self.search_var, width=30).pack(side="left", padx=4)
        ttk.Button(search_frame, text="Search", command=self.search_students).pack(side="left", padx=4)
        ttk.Button(search_frame, text="Show All", command=self.reset_search).pack(side="left", padx=4)

        table_frame = ttk.Frame(self.root, padding=12)
        table_frame.pack(fill="both", expand=True)

        columns = ("roll_no", "name", "branch", "semester", "marks")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        self.tree.heading("roll_no", text="Roll No")
        self.tree.heading("name", text="Full Name")
        self.tree.heading("branch", text="Branch")
        self.tree.heading("semester", text="Semester")
        self.tree.heading("marks", text="Marks (%)")

        self.tree.column("roll_no", width=100, anchor="center")
        self.tree.column("name", width=260)
        self.tree.column("branch", width=100, anchor="center")
        self.tree.column("semester", width=100, anchor="center")
        self.tree.column("marks", width=120, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.tree.bind("<<TreeviewSelect>>", self.on_select_row)

    def validate_inputs(self):
        roll = self.roll_var.get().strip()
        name = self.name_var.get().strip()
        branch = self.branch_var.get().strip()
        if not roll or not name or not branch:
            messagebox.showwarning("Validation", "Roll No, Name, and Branch are required")
            return None
        try:
            semester = int(self.sem_var.get().strip())
            marks = float(self.marks_var.get().strip())
        except ValueError:
            messagebox.showerror("Validation", "Semester must be an integer and Marks must be a number")
            return None
        if not (0 <= marks <= 100):
            messagebox.showwarning("Validation", "Marks must be between 0 and 100")
            return None
        return roll, name, branch, semester, marks

    def add_student(self):
        parsed = self.validate_inputs()
        if not parsed:
            return
        try:
            self.db.add_student(*parsed)
            self.load_students()
            self.clear_form()
            messagebox.showinfo("Success", "Student record added")
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate Roll No", "A student with this Roll No already exists")

    def update_student(self):
        parsed = self.validate_inputs()
        if not parsed:
            return
        updated = self.db.update_student(*parsed)
        if updated:
            self.load_students()
            messagebox.showinfo("Success", "Student record updated")
        else:
            messagebox.showwarning("Not Found", "No student found with that Roll No")

    def delete_student(self):
        roll = self.roll_var.get().strip()
        if not roll:
            messagebox.showwarning("Select Record", "Enter or select a Roll No to delete")
            return
        deleted = self.db.delete_student(roll)
        if deleted:
            self.load_students()
            self.clear_form()
            messagebox.showinfo("Deleted", "Student record deleted")
        else:
            messagebox.showwarning("Not Found", "No student found with that Roll No")

    def clear_form(self):
        self.roll_var.set("")
        self.name_var.set("")
        self.branch_var.set("CO")
        self.sem_var.set("4")
        self.marks_var.set("")

    def load_students(self, rows=None):
        for item in self.tree.get_children():
            self.tree.delete(item)
        records = self.db.get_all_students() if rows is None else rows
        for row in records:
            self.tree.insert("", "end", values=row)

    def search_students(self):
        keyword = self.search_var.get().strip()
        if not keyword:
            self.load_students()
            return
        self.load_students(self.db.search_students(keyword))

    def reset_search(self):
        self.search_var.set("")
        self.load_students()

    def on_select_row(self, _event):
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0], "values")
        self.roll_var.set(values[0])
        self.name_var.set(values[1])
        self.branch_var.set(values[2])
        self.sem_var.set(values[3])
        self.marks_var.set(values[4])

    def export_csv(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")])
        if not path:
            return
        count = self.db.export_csv(path)
        messagebox.showinfo("Export Complete", f"Exported {count} student record(s) to CSV")

    def on_close(self):
        self.db.close()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    StudentManagementApp(root)
    root.mainloop()
