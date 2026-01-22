import tkinter as tk
from tkinter import messagebox
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Amount", "Category"])


def add_expense():
    amount = amount_entry.get()
    category = category_entry.get()

    if amount == "" or category == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "Amount must be a number")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category])

    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)

    load_expenses()


def load_expenses():
    expense_list.delete(0, tk.END)
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            expense_list.insert(tk.END, f"{row[0]} | ₹{row[1]} | {row[2]}")
            total += float(row[1])

    total_label.config(text=f"Total Expense: ₹{total}")


root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x450")

tk.Label(root, text="Expense Tracker", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack(pady=5)

tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack(pady=5)

tk.Button(root, text="Add Expense", command=add_expense).pack(pady=10)

expense_list = tk.Listbox(root, width=45)
expense_list.pack(pady=10)

total_label = tk.Label(root, text="Total Expense: ₹0", font=("Arial", 12, "bold"))
total_label.pack(pady=10)


root.mainloop()
