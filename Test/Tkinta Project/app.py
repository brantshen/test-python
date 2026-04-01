from tkinter import *
from tkinter import messagebox
import sqlite3


connection = sqlite3.connect("students.db")
cursor = connection.cursor()
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        gender TEXT NOT NULL,
        course TEXT NOT NULL
    )
    """
)
connection.commit()


def load_students():
    records_listbox.delete(0, END)
    cursor.execute("SELECT name, age, gender, course FROM students")
    rows = cursor.fetchall()

    for row in rows:
        student_record = (
            "Name: " + row[0]
            + " | Age: " + str(row[1])
            + " | Gender: " + row[2]
            + " | Course: " + row[3]
        )
        records_listbox.insert(END, student_record)


def submit_form():
    name = name_entry.get().strip()
    age = age_entry.get().strip()
    gender = gender_var.get()
    course = course_entry.get().strip()

    if name == "" or age == "" or gender == "" or course == "":
        messagebox.showerror("Input Error", "Please fill in all fields.")
        return

    if not age.isdigit():
        messagebox.showerror("Input Error", "Age must be numeric.")
        return

    cursor.execute(
        "INSERT INTO students (name, age, gender, course) VALUES (?, ?, ?, ?)",
        (name, int(age), gender, course),
    )
    connection.commit()

    load_students()
    clear_form()


def clear_form():
    name_entry.delete(0, END)
    age_entry.delete(0, END)
    course_entry.delete(0, END)
    gender_var.set("")
    name_entry.focus()


def close_app():
    connection.close()
    app.destroy()


app = Tk()
app.title("Student Registration Form")
app.geometry("500x420")

Label(app, text="Student Registration Form", font=("Arial", 16, "bold")).pack(pady=10)

form_frame = Frame(app)
form_frame.pack(pady=10)

Label(form_frame, text="Student Name:").grid(row=0, column=0, padx=10, pady=8, sticky=W)
name_entry = Entry(form_frame, width=30)
name_entry.grid(row=0, column=1, padx=10, pady=8)

Label(form_frame, text="Age:").grid(row=1, column=0, padx=10, pady=8, sticky=W)
age_entry = Entry(form_frame, width=30)
age_entry.grid(row=1, column=1, padx=10, pady=8)

Label(form_frame, text="Gender:").grid(row=2, column=0, padx=10, pady=8, sticky=W)
gender_var = StringVar()
gender_frame = Frame(form_frame)
gender_frame.grid(row=2, column=1, padx=10, pady=8, sticky=W)

Radiobutton(gender_frame, text="Male", variable=gender_var, value="Male").pack(side=LEFT)
Radiobutton(gender_frame, text="Female", variable=gender_var, value="Female").pack(side=LEFT)

Label(form_frame, text="Course:").grid(row=3, column=0, padx=10, pady=8, sticky=W)
course_entry = Entry(form_frame, width=30)
course_entry.grid(row=3, column=1, padx=10, pady=8)

button_frame = Frame(app)
button_frame.pack(pady=10)

Button(button_frame, text="Submit", width=10, command=submit_form).grid(row=0, column=0, padx=5)
Button(button_frame, text="Clear", width=10, command=clear_form).grid(row=0, column=1, padx=5)
Button(button_frame, text="Exit", width=10, command=close_app).grid(row=0, column=2, padx=5)

Label(app, text="Registered Students").pack(pady=5)

records_listbox = Listbox(app, width=65, height=10)
records_listbox.pack(pady=10)

load_students()
name_entry.focus()
app.protocol("WM_DELETE_WINDOW", close_app)
app.mainloop()
