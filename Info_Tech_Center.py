import tkinter as tk
from datetime import datetime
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
    new_label.pack(pady=80)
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
        gaslow.pack(pady = 40)  

    weatheris = tk.Label(
        new_window,
        text="The weather is",
        font=("Arial", 40, "bold"),
        fg="white",
        bg="#101820"
    )
    weatheris.pack(pady = 1)

    #raning cloudy thundering sunny snowing night
    weather_choose = random.randint(1, 6)
    if weather_choose == 1:
        current_weather = "raining"
    if weather_choose == 2:
        current_weather = "cloudy"
    if weather_choose == 3:
        current_weather = "thundering"
    if weather_choose == 4:
        current_weather = "sunny"
    if weather_choose == 5:
        current_weather = "snowing"
    if weather_choose == 6:
        current_weather = "night"

    weathercurrent = tk.Label(
       new_window,
        text= current_weather,
        font=("Arial", 40, "bold"),
        fg="white",
        bg="#101820"
    )
    weathercurrent.pack(pady = 1)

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