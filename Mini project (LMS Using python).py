#library
scikit-learn installed:
pip install scikit-learn
program:
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

# ------------------------------
# Simple ML Text Grader (Dummy)
# ------------------------------
def grade_text_answer(student_answer):
    model_answer = "Overfitting occurs when a model learns noise from training data and fails to generalize."
    # Very simple grading (based on shared words)
    common = len(set(student_answer.lower().split()) & set(model_answer.lower().split()))
    total = len(set(model_answer.lower().split()))
    score = round((common / total) * 100, 2)
    return score

# ------------------------------
# LMS Functions
# ------------------------------
students = {"Alice": {}, "Bob": {}}
assignments = [
    {"id": 1, "title": "Explain Overfitting", "type": "text"},
    {"id": 2, "title": "ML Metric MCQ", "type": "mcq", "options": ["Accuracy", "RMSE", "F1-Score", "MAE"], "correct": "F1-Score"},
]

def submit_assignment():
    student = student_var.get()
    assign = assignment_var.get()
    content = answer_text.get("1.0", tk.END).strip()
    if not student or not assign or not content:
        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    for a in assignments:
        if a["title"] == assign:
            if a["type"] == "text":
                score = grade_text_answer(content)
            elif a["type"] == "mcq":
                score = 100.0 if content.strip().lower() == a["correct"].lower() else 0.0
            else:
                score = 0.0

            students[student][a["title"]] = score
            messagebox.showinfo("Submitted", f"Assignment graded!\nScore: {score}%")
            update_progress()
            break

def update_progress():
    for i in progress_tree.get_children():
        progress_tree.delete(i)
    for s, record in students.items():
        total = len(assignments)
        done = len(record)
        completion = round((done / total) * 100, 2)
        avg = round(sum(record.values()) / done, 2) if done else 0
        progress_tree.insert("", tk.END, values=(s, f"{completion}%", f"{avg}%"))

def run_code():
    code = ide_text.get("1.0", tk.END)
    output_box.delete("1.0", tk.END)
    try:
        exec_env = {}
        exec(code, exec_env)
        output_box.insert(tk.END, "Code executed successfully.\n")
    except Exception as e:
        output_box.insert(tk.END, f"Error: {e}\n")

# ------------------------------
# GUI Setup
# ------------------------------
root = tk.Tk()
root.title("Advanced ML LMS (Tkinter)")
root.geometry("950x600")
root.configure(bg="#eef2f3")

# Tabs
notebook = ttk.Notebook(root)
notebook.pack(fill='both', expand=True, padx=10, pady=10)

# ------------------------------
# Tab 1: Assignments
# ------------------------------
tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="Assignments")

tk.Label(tab1, text="Student Name:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
student_var = tk.StringVar()
student_cb = ttk.Combobox(tab1, textvariable=student_var, values=list(students.keys()))
student_cb.grid(row=0, column=1, padx=5, pady=5)

tk.Label(tab1, text="Assignment:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
assignment_var = tk.StringVar()
assignment_cb = ttk.Combobox(tab1, textvariable=assignment_var, values=[a["title"] for a in assignments])
assignment_cb.grid(row=1, column=1, padx=5, pady=5)

tk.Label(tab1, text="Answer / Code:").grid(row=2, column=0, sticky="nw", padx=5, pady=5)
answer_text = scrolledtext.ScrolledText(tab1, width=60, height=10)
answer_text.grid(row=2, column=1, padx=5, pady=5)

submit_btn = ttk.Button(tab1, text="Submit Assignment", command=submit_assignment)
submit_btn.grid(row=3, column=1, sticky="e", padx=5, pady=5)

# ------------------------------
# Tab 2: IDE (Run Code)
# ------------------------------
tab2 = ttk.Frame(notebook)
notebook.add(tab2, text="IDE")

tk.Label(tab2, text="Write Python Code Below:").pack(anchor="w", padx=5, pady=5)
ide_text = scrolledtext.ScrolledText(tab2, width=100, height=15)
ide_text.pack(padx=5, pady=5)

run_btn = ttk.Button(tab2, text="Run Code", command=run_code)
run_btn.pack(pady=5)

tk.Label(tab2, text="Output:").pack(anchor="w", padx=5, pady=5)
output_box = scrolledtext.ScrolledText(tab2, width=100, height=10)
output_box.pack(padx=5, pady=5)

# ------------------------------
# Tab 3: Progress Tracker
# ------------------------------
tab3 = ttk.Frame(notebook)
notebook.add(tab3, text="Progress Tracker")

columns = ("Student", "Completion", "Average Score")
progress_tree = ttk.Treeview(tab3, columns=columns, show="headings", height=10)
for col in columns:
    progress_tree.heading(col, text=col)
    progress_tree.column(col, anchor="center", width=200)
progress_tree.pack(fill="both", padx=10, pady=10)

update_progress()

root.mainloop()

