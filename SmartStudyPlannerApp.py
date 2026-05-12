# Smart Study Planner Plus
# Student name: Samantha Ochoa-Terriquez
# Course: BUS 472

import tkinter as tk
from tkinter import ttk, messagebox

# This list stores every task the user saves.
tasks = []

# This creates the main window.
root = tk.Tk()

# This gives the window a title.
root.title("Smart Study Planner Plus")

# This sets the window size.
root.geometry("1000x760")

# This changes the background color.
root.configure(bg="#f7f4ef")

# This label shows the main title.
title_label = tk.Label(
    root,
    text="Smart Study Planner Plus",
    font=("Helvetica", 20, "bold"),
    bg="#f7f4ef"
)
title_label.grid(row=0, column=0, columnspan=2, pady=(15, 5))

# This label explains what the app does.
subtitle_label = tk.Label(
    root,
    text="A student tool that ranks tasks, measures urgency, and gives study advice.",
    font=("Helvetica", 11),
    bg="#f7f4ef"
)
subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 15))

# This label and entry let the user type the task name.
task_label = tk.Label(root, text="Task Name:", bg="#f7f4ef", font=("Helvetica", 11))
task_label.grid(row=2, column=0, sticky="e", padx=10, pady=5)
task_entry = tk.Entry(root, width=40)
task_entry.grid(row=2, column=1, sticky="w", padx=10, pady=5)

# This lets the user type how many minutes the task may take.
minutes_label = tk.Label(root, text="Minutes Needed:", bg="#f7f4ef", font=("Helvetica", 11))
minutes_label.grid(row=3, column=0, sticky="e", padx=10, pady=5)
minutes_entry = tk.Entry(root, width=40)
minutes_entry.grid(row=3, column=1, sticky="w", padx=10, pady=5)

# This lets the user choose the priority level.
priority_label = tk.Label(root, text="Priority Level:", bg="#f7f4ef", font=("Helvetica", 11))
priority_label.grid(row=4, column=0, sticky="e", padx=10, pady=5)
priority_box = ttk.Combobox(
    root,
    values=["High", "Medium", "Low"],
    width=37,
    state="readonly"
)
priority_box.grid(row=4, column=1, sticky="w", padx=10, pady=5)
priority_box.set("Medium")

# This lets the user choose a task category.
category_label = tk.Label(root, text="Category:", bg="#f7f4ef", font=("Helvetica", 11))
category_label.grid(row=5, column=0, sticky="e", padx=10, pady=5)
category_box = ttk.Combobox(
    root,
    values=["Homework", "Quiz", "Exam", "Project"],
    width=37,
    state="readonly"
)
category_box.grid(row=5, column=1, sticky="w", padx=10, pady=5)
category_box.set("Homework")

# This lets the user type how many days are left.
due_label = tk.Label(root, text="Days Until Due:", bg="#f7f4ef", font=("Helvetica", 11))
due_label.grid(row=6, column=0, sticky="e", padx=10, pady=5)
due_entry = tk.Entry(root, width=40)
due_entry.grid(row=6, column=1, sticky="w", padx=10, pady=5)

# This title labels the output area.
output_title = tk.Label(
    root,
    text="Task Summary",
    font=("Helvetica", 12, "bold"),
    bg="#f7f4ef"
)
output_title.grid(row=8, column=0, columnspan=2, pady=(18, 5))

# This frame holds the text box and scrollbar.
output_frame = tk.Frame(root, bg="#f7f4ef")
output_frame.grid(row=9, column=0, columnspan=2, padx=18, pady=10)

# This text box will show the tasks and summary.
output_box = tk.Text(
    output_frame,
    width=95,
    height=22,
    font=("Courier", 10),
    wrap="word",
    bd=2,
    relief="solid"
)
output_box.grid(row=0, column=0)

# This adds a vertical scrollbar to the output box.
scrollbar = tk.Scrollbar(output_frame, command=output_box.yview)
scrollbar.grid(row=0, column=1, sticky="ns")
output_box.config(yscrollcommand=scrollbar.set)

def calculate_recommendation(priority, minutes_needed, days_left, category):
    # This function gives advice based on the task details.
    if category == "Exam" and days_left <= 2:
        return "Start reviewing now and split study time across today and tomorrow."
    elif category == "Project" and minutes_needed >= 90:
        return "Break this project into smaller parts and start early."
    elif priority == "High" and days_left <= 1 and minutes_needed >= 60:
        return "Start now and split into two focused sessions."
    elif priority == "High" and days_left <= 1:
        return "Do this first today."
    elif priority == "Medium" and days_left <= 2:
        return "Complete this after urgent tasks."
    else:
        return "Schedule this into your next study block."

def calculate_urgency_score(priority, minutes_needed, days_left, category):
    # This function creates a score to measure urgency.
    priority_points = {"High": 5, "Medium": 3, "Low": 1}
    category_points = {"Homework": 1, "Quiz": 2, "Exam": 4, "Project": 3}

    score = priority_points[priority] + category_points[category]

    if minutes_needed >= 90:
        score += 3
    elif minutes_needed >= 45:
        score += 2
    else:
        score += 1

    if days_left <= 1:
        score += 5
    elif days_left <= 3:
        score += 3
    else:
        score += 1

    return score

def calculate_stress_level(score):
    # This function turns the urgency score into a stress label.
    if score >= 11:
        return "High"
    elif score >= 7:
        return "Medium"
    else:
        return "Low"

def refresh_output():
    # This function clears the box and redraws all saved tasks.
    output_box.delete("1.0", tk.END)

    output_box.insert(tk.END, "Task Summary Report\n")
    output_box.insert(tk.END, "=" * 90 + "\n\n")

    high_count = 0
    due_soon_count = 0
    exam_count = 0

    sorted_tasks = sorted(tasks, key=lambda item: item["score"], reverse=True)

    for number, item in enumerate(sorted_tasks, start=1):
        if item["priority"] == "High":
            high_count += 1
        if item["days_left"] <= 2:
            due_soon_count += 1
        if item["category"] == "Exam":
            exam_count += 1

        output_box.insert(tk.END, f"Task {number}\n")
        output_box.insert(tk.END, f"Name: {item['task']}\n")
        output_box.insert(tk.END, f"Category: {item['category']}\n")
        output_box.insert(tk.END, f"Minutes Needed: {item['minutes']}\n")
        output_box.insert(tk.END, f"Priority Level: {item['priority']}\n")
        output_box.insert(tk.END, f"Days Until Due: {item['days_left']}\n")
        output_box.insert(tk.END, f"Urgency Score: {item['score']}\n")
        output_box.insert(tk.END, f"Stress Level: {item['stress']}\n")
        output_box.insert(tk.END, f"Recommendation: {item['tip']}\n")
        output_box.insert(tk.END, "-" * 90 + "\n")

    output_box.insert(tk.END, "\nOverall Summary\n")
    output_box.insert(tk.END, f"Total tasks: {len(tasks)}\n")
    output_box.insert(tk.END, f"High priority tasks: {high_count}\n")
    output_box.insert(tk.END, f"Tasks due soon: {due_soon_count}\n")
    output_box.insert(tk.END, f"Exam tasks: {exam_count}\n")

def add_task():
    # This function runs when the user clicks Save Task.
    task_name = task_entry.get().strip()
    minutes_text = minutes_entry.get().strip()
    priority = priority_box.get()
    category = category_box.get()
    due_text = due_entry.get().strip()

    if task_name == "" or minutes_text == "" or due_text == "":
        messagebox.showerror("Missing Information", "Please complete all fields.")
        return

    try:
        minutes_needed = int(minutes_text)
        days_left = int(due_text)
    except ValueError:
        messagebox.showerror("Invalid Number", "Minutes and days must be whole numbers.")
        return

    if minutes_needed <= 0 or days_left < 0:
        messagebox.showerror("Invalid Value", "Minutes must be above zero and days cannot be negative.")
        return

    tip = calculate_recommendation(priority, minutes_needed, days_left, category)
    score = calculate_urgency_score(priority, minutes_needed, days_left, category)
    stress = calculate_stress_level(score)

    tasks.append(
        {
            "task": task_name,
            "minutes": minutes_needed,
            "priority": priority,
            "category": category,
            "days_left": days_left,
            "score": score,
            "stress": stress,
            "tip": tip
        }
    )

    refresh_output()

    task_entry.delete(0, tk.END)
    minutes_entry.delete(0, tk.END)
    due_entry.delete(0, tk.END)
    priority_box.set("Medium")
    category_box.set("Homework")

def clear_tasks():
    # This function deletes all saved tasks after asking the user first.
    if messagebox.askyesno("Clear All", "Do you want to remove all tasks?"):
        tasks.clear()
        refresh_output()

# This button saves a new task.
save_button = tk.Button(
    root,
    text="Save Task",
    command=add_task,
    width=20
)
save_button.grid(row=7, column=0, pady=10)

# This button clears all tasks.
clear_button = tk.Button(
    root,
    text="Clear All Tasks",
    command=clear_tasks,
    width=20
)
clear_button.grid(row=7, column=1, pady=10)

# This keeps the app running.
root.mainloop()
