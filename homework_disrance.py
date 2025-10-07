from tkinter import *

window = Tk()
window.title("Distance Calculator")
window.geometry("400x300")
window.config(bg="white")

def calculate_distance():
    t = float(time_entry.get())   
    s = float(speed_entry.get())  
    d = t * s                     
    result_label.config(text="Distance Covered: " + str(d) + " km", fg="green")

# Title
title_label = Label(window, text="Distance Calculator", font=("Calibri", 20, "bold"), bg="white")
title_label.grid(row=0, column=0, columnspan=2, pady=10)

# Time input
time_label = Label(window, text="Enter Time (hours):", font=("Calibri", 12), bg="white")
time_label.grid(row=1, column=0, pady=5, padx=5, sticky="e")

time_entry = Entry(window, font=("Calibri", 12))
time_entry.grid(row=1, column=1, pady=5, padx=5)

# Speed input
speed_label = Label(window, text="Enter Speed (km/h):", font=("Calibri", 12), bg="white")
speed_label.grid(row=2, column=0, pady=5, padx=5, sticky="e")

speed_entry = Entry(window, font=("Calibri", 12))
speed_entry.grid(row=2, column=1, pady=5, padx=5)

# Button
calc_btn = Button(window, text="Calculate Distance", font=("Calibri", 12), bg="lightblue", command=calculate_distance)
calc_btn.grid(row=3, column=0, columnspan=2, pady=15)

# Result
result_label = Label(window, text="Distance Covered: ---", font=("Calibri", 14, "bold"), bg="white")
result_label.grid(row=4, column=0, columnspan=2, pady=10)

window.mainloop()
