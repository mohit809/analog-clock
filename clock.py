import tkinter as tk
import time
import math

#main window
root = tk.Tk()
root.title("Analog Clock")
root.geometry("400x400")
root.configure(bg="skyblue")

canvas = tk.Canvas(root, width=400, height=400, bg="skyblue", highlightthickness=0)
canvas.pack()

# clock center 
center_x, center_y = 200, 200
radius = 150

# clock face
canvas.create_oval(center_x-radius, center_y-radius, center_x+radius, center_y+radius, width=4, outline="black")

#   clock face
for i in range(1, 13):
    angle = math.radians(i * 30 - 90)
    x = center_x + 120 * math.cos(angle)
    y = center_y + 120 * math.sin(angle)
    canvas.create_text(x, y, text=str(i), font=("Arial", 14, "bold"))

#  update clock hands
def update_clock():
    canvas.delete("hands")  # remove previous hands
    
    t = time.localtime()
    hours, minutes, seconds = t.tm_hour, t.tm_min, t.tm_sec

    # Hour hand
    hour_angle = math.radians((hours % 12 + minutes / 60) * 30 - 90)
    hour_x = center_x + 70 * math.cos(hour_angle)
    hour_y = center_y + 70 * math.sin(hour_angle)
    canvas.create_line(center_x, center_y, hour_x, hour_y, width=6, fill="black", tags="hands")

    # Minute hand
    minute_angle = math.radians(minutes * 6 - 90)
    min_x = center_x + 100 * math.cos(minute_angle)
    min_y = center_y + 100 * math.sin(minute_angle)
    canvas.create_line(center_x, center_y, min_x, min_y, width=4, fill="blue", tags="hands")

    # Second hand
    second_angle = math.radians(seconds * 6 - 90)
    sec_x = center_x + 120 * math.cos(second_angle)
    sec_y = center_y + 120 * math.sin(second_angle)
    canvas.create_line(center_x, center_y, sec_x, sec_y, width=2, fill="red", tags="hands")

    root.after(1000, update_clock) 

# start clock
update_clock()
root.mainloop()
