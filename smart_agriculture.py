
import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Smart Agriculture Monitoring System")
root.geometry("950x650")
root.configure(bg="#edf5e9")

farmers = []
crops = []

title = tk.Label(
    root,
    text="🌱 SMART AGRICULTURE MONITORING SYSTEM",
    font=("Arial", 20, "bold"),
    bg="#246b35",
    fg="white",
    pady=18
)
title.pack(fill="x")

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=15, pady=15)

# Farmer Management
farmer_tab = tk.Frame(notebook, bg="#edf5e9")
notebook.add(farmer_tab, text="Farmer Management")

tk.Label(farmer_tab, text="Farmer Name", bg="#edf5e9").pack(pady=5)
farmer_name = tk.Entry(farmer_tab, width=35)
farmer_name.pack()

tk.Label(farmer_tab, text="Location", bg="#edf5e9").pack(pady=5)
farmer_location = tk.Entry(farmer_tab, width=35)
farmer_location.pack()

farmer_list = tk.Listbox(farmer_tab, width=80, height=12)
farmer_list.pack(pady=15)

def add_farmer():
    name = farmer_name.get().strip()
    location = farmer_location.get().strip()

    if not name or not location:
        messagebox.showwarning("Warning", "Enter all farmer details")
        return

    farmers.append((name, location))
    farmer_list.insert(tk.END, f"Farmer: {name} | Location: {location}")

    farmer_name.delete(0, tk.END)
    farmer_location.delete(0, tk.END)

tk.Button(
    farmer_tab,
    text="Add Farmer",
    command=add_farmer,
    bg="#246b35",
    fg="white",
    width=20
).pack(pady=5)

# Crop Management
crop_tab = tk.Frame(notebook, bg="#edf5e9")
notebook.add(crop_tab, text="Crop Management")

tk.Label(crop_tab, text="Crop Name", bg="#edf5e9").pack(pady=5)
crop_name = tk.Entry(crop_tab, width=35)
crop_name.pack()

tk.Label(crop_tab, text="Field Area (Acres)", bg="#edf5e9").pack(pady=5)
crop_area = tk.Entry(crop_tab, width=35)
crop_area.pack()

tk.Label(crop_tab, text="Crop Type", bg="#edf5e9").pack(pady=5)
crop_type = ttk.Combobox(
    crop_tab,
    values=["Rice", "Wheat", "Maize", "Cotton", "Sugarcane", "Vegetables"],
    width=32
)
crop_type.pack()

crop_list = tk.Listbox(crop_tab, width=80, height=10)
crop_list.pack(pady=15)

def add_crop():
    name = crop_name.get().strip()
    area = crop_area.get().strip()
    kind = crop_type.get().strip()

    if not name or not area or not kind:
        messagebox.showwarning("Warning", "Enter all crop details")
        return

    try:
        if float(area) <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter a valid positive area")
        return

    crops.append((name, area, kind))
    crop_list.insert(
        tk.END,
        f"Crop: {name} | Area: {area} Acres | Type: {kind}"
    )

    crop_name.delete(0, tk.END)
    crop_area.delete(0, tk.END)
    crop_type.set("")

tk.Button(
    crop_tab,
    text="Add Crop",
    command=add_crop,
    bg="#246b35",
    fg="white",
    width=20
).pack(pady=5)

# Weather Dashboard
weather_tab = tk.Frame(notebook, bg="#edf5e9")
notebook.add(weather_tab, text="Weather Dashboard")

tk.Label(
    weather_tab,
    text="Weather Information Dashboard",
    font=("Arial", 18, "bold"),
    bg="#edf5e9",
    fg="#246b35"
).pack(pady=25)

weather_data = [
    ("Temperature", "29°C"),
    ("Humidity", "68%"),
    ("Rainfall", "Moderate"),
    ("Weather", "Partly Cloudy")
]

for label, value in weather_data:
    tk.Label(
        weather_tab,
        text=f"{label}: {value}",
        font=("Arial", 14),
        bg="#edf5e9"
    ).pack(pady=12)

tk.Label(
    weather_tab,
    text="Note: Demonstration data, not live weather information.",
    bg="#edf5e9",
    fg="#777777"
).pack(pady=20)

# Irrigation Recommendations
irrigation_tab = tk.Frame(notebook, bg="#edf5e9")
notebook.add(irrigation_tab, text="Irrigation")

tk.Label(
    irrigation_tab,
    text="Smart Irrigation Recommendation",
    font=("Arial", 18, "bold"),
    bg="#edf5e9",
    fg="#246b35"
).pack(pady=25)

tk.Label(
    irrigation_tab,
    text="Select Soil Condition:",
    font=("Arial", 12),
    bg="#edf5e9"
).pack(pady=10)

soil = ttk.Combobox(
    irrigation_tab,
    values=["Dry", "Normal", "Wet"],
    width=30,
    state="readonly"
)
soil.pack(pady=10)

result = tk.Label(
    irrigation_tab,
    text="Select a soil condition",
    font=("Arial", 14, "bold"),
    bg="#edf5e9",
    fg="#246b35"
)
result.pack(pady=25)

def recommend():
    condition = soil.get()

    recommendations = {
        "Dry": "Check crop water needs and consider irrigation.",
        "Normal": "Soil moisture appears suitable. Monitor regularly.",
        "Wet": "Avoid additional watering and check drainage."
    }

    if condition:
        result.config(text=recommendations[condition])
    else:
        messagebox.showwarning("Warning", "Select soil condition")

tk.Button(
    irrigation_tab,
    text="Get Recommendation",
    command=recommend,
    bg="#246b35",
    fg="white",
    width=22
).pack(pady=10)

# Farming Tips
tips_tab = tk.Frame(notebook, bg="#edf5e9")
notebook.add(tips_tab, text="Farming Tips")

tk.Label(
    tips_tab,
    text="Useful Farming Tips",
    font=("Arial", 18, "bold"),
    bg="#edf5e9",
    fg="#246b35"
).pack(pady=25)

tips = [
    "1. Test soil quality regularly.",
    "2. Choose suitable crops for your region.",
    "3. Maintain proper irrigation.",
    "4. Use fertilizers according to soil requirements.",
    "5. Monitor crops regularly for pests.",
    "6. Follow sustainable farming practices."
]

for tip in tips:
    tk.Label(
        tips_tab,
        text=tip,
        font=("Arial", 12),
        bg="#edf5e9",
        anchor="w"
    ).pack(pady=8, padx=30, anchor="w")

root.mainloop()
