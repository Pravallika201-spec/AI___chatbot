# frontend.py
import tkinter as tk
from tkinter import messagebox, scrolledtext
from backend import get_ayurvedic_medicine  # Import backend logic

def on_submit():
    disease = entry.get().strip()
    if not disease:
        messagebox.showwarning("Input Error", "Please enter a health problem.")
        return

    result_box.delete(1.0, tk.END)
    result_box.insert(tk.END, "Fetching suggestions...\n")

    try:
        result = get_ayurvedic_medicine(disease)
        result_box.delete(1.0, tk.END)
        result_box.insert(tk.END, result)
    except Exception as e:
        result_box.delete(1.0, tk.END)
        result_box.insert(tk.END, f"Error: {str(e)}")

# GUI Setup
root = tk.Tk()
root.title("Ayurvedic Medicine Chatbot")
root.geometry("500x400")
root.config(bg="#e0f2f1")

tk.Label(root, text="Enter your health problem:", bg="#e0f2f1").pack(pady=10)
entry = tk.Entry(root, width=50)
entry.pack(pady=5)

tk.Button(root, text="Get Medicines", command=on_submit, bg="teal", fg="white").pack(pady=10)

result_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=60, height=15)
result_box.pack(padx=10, pady=10)

root.mainloop()