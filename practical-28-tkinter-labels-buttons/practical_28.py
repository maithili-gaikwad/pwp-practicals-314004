import tkinter as tk

count = 0

def on_click():
    global count
    count += 1
    status_label.config(text=f"Button clicked {count} time(s)")

def on_reset():
    global count
    count = 0
    status_label.config(text="Counter reset to 0")

window = tk.Tk()
window.title("Tkinter Labels and Buttons")
window.geometry("380x220")

title_label = tk.Label(window, text="Welcome to Tkinter GUI", font=("Segoe UI", 14, "bold"))
title_label.pack(pady=14)

status_label = tk.Label(window, text="Click the button below", font=("Segoe UI", 11))
status_label.pack(pady=8)

click_btn = tk.Button(window, text="Click Me", width=14, command=on_click)
click_btn.pack(pady=6)

reset_btn = tk.Button(window, text="Reset", width=14, command=on_reset)
reset_btn.pack(pady=6)

window.mainloop()
