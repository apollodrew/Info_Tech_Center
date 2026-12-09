
import tkinter as tk
from datetime import datetime

new_window = tk.Tk()
new_window.title("Car Welcome Screen")
new_window.geometry("1920x1080")
new_window.configure(bg="#101820")

# Function to update the clock
def update_clock():
    now = datetime.now().strftime("%I:%M")
    clock.config(text=now)
    new_window.after(1, update_clock)

clock = tk.Label(
    new_window,
    text="",
    font=("Arial", 60, "bold"),
    fg="white",
    bg="#101820"
)
clock.pack(pady=25)

# Start the clock
update_clock()

new_window.mainloop()