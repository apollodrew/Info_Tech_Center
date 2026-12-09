
import tkinter as tk

# Create the main window
window = tk.Tk()

window.title("Car Welcome Screen")
window.geometry("1920x1080")
window.configure(bg="#101820")
import random
gasper = random.randint(0, 100)
# Function to open the new window

def open_new_window():
    new_window = tk.Toplevel(window)
    new_window.title("Dashboard")
    new_window.geometry("1920x1080")
    new_window.configure(bg="#101820")

    # Hide the old window
    window.withdraw()

    # Close the old window when the new one closes
    new_window.protocol("WM_DELETE_WINDOW", window.destroy)

    # Add content to the new window
    new_label = tk.Label(
        new_window,
        text="WELCOME TO YOUR DASHBOARD",
        font=("Arial", 80, "bold"),
        fg="white",
        bg="#101820"
    )
    #                                       put weather here
    new_label.pack(pady=100)

    gas = tk.Label(
        new_window,
        text="Gas = "+ str(gasper) +"%",
        font=("Arial", 20, "bold"),
        fg="white",
        bg="#101820"
    )

    gas.pack(pady = 10)

    if gasper < 21:
        gaslow = tk.Label(
            new_window,
            text="gas needs refilled",
            font=("Arial", 30, "bold"),
            fg="white",
            bg="#101820"
    )  
        gaslow.pack(pady = 10)

# Welcome message
welcome_label = tk.Label(
    window,
    text="WELCOME",
    font=("Arial", 100, "bold"),
    fg="white",
    bg="#101820"
)

welcome_label.pack(pady=30)


# Driver message
driver_label = tk.Label(
    window,
    text="Your journey starts here!",
    font=("Arial", 50),
    fg="#40C4FF",
    bg="#101820"
)

driver_label.pack(pady=20)


# Start button
start_button = tk.Button(
    window,
    text="START YOUR JOURNEY",
    font=("Arial", 64, "bold"),
    bg="#1687C9",
    fg="white",
    padx=0,
    pady=0,
    command = open_new_window
)

start_button.pack(pady=120)

# Keep the window running
window.mainloop()
