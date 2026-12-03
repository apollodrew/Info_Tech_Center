import tkinter as tk

# Create the main window
window = tk.Tk()

# Set window title
window.title("Car Welcome Screen")

# Set screen size
window.geometry("800x480000")

# Set background color
window.configure(bg="#101820")

# Create welcome message
welcome_label = tk.Label(
    window,
    text="WELCOME",
    font=("Arial", 40, "bold"),
    fg="white",
    bg="#101820"
)

welcome_label.pack(pady=60)

# Create driver message
driver_label = tk.Label(
    window,
    text="Your journey starts here!",
    font=("Arial", 20),
    fg="#40C4FF",
    bg="#101820"
)

driver_label.pack(pady=20)

# Create start button
start_button = tk.Button(
    window,
    text="START YOUR JOURNEY",
    font=("Arial", 16, "bold"),
    bg="#1687C9",
    fg="white",
    padx=20,
    pady=10
)

start_button.pack(pady=30)

random_text = tk.Button(
    window,
    text="AAAAA",
    font=("Arial", 75, "bold"),
    bg="#ffdd00",
    fg="#000000",
    padx=10,
    pady=10
)

random_text.pack(pady=10)

# Keep the window running
window.mainloop()