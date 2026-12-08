import tkinter as tk
new_window = tk.Tk()
new_window.title("Car Welcome Screen")
new_window.geometry("1920x1080")
new_window.configure(bg="#101820")

from datetime import datetime
import time
while True:
    now = datetime.now().strftime("%I:%M")
    time.sleep(0.1)
time = tk.Label(
    new_window,
    text=now,
    font=("Arial", 60, "bold"),
    fg="white",
    bg="#101820"
)
time.pack(pady = 20)
new_window.mainloop()