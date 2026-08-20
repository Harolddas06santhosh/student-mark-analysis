import pandas as pd
import matplotlib.pyplot as plt
import os

# Get the project folder
project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset path
file_path = os.path.join(project_folder, "data", "marks.csv")

# Read dataset
data = pd.read_csv(file_path)

# Calculate total and average
data["Total"] = data["Maths"] + data["Science"] + data["English"]
data["Average"] = data["Total"] / 3

# Display results
print("STUDENT MARKS ANALYSIS")
print("----------------------")
print(data)

# Find top student
top_student = data.loc[data["Average"].idxmax()]

print("\nTop Student:", top_student["Name"])
print("Average:", round(top_student["Average"], 2))

# Create visuals folder
visual_folder = os.path.join(project_folder, "visuals")
os.makedirs(visual_folder, exist_ok=True)

# Create chart
plt.figure(figsize=(8, 5))
plt.bar(data["Name"], data["Total"])
plt.title("Total Marks of Students")
plt.xlabel("Student")
plt.ylabel("Total Marks")

# Save chart
chart_path = os.path.join(visual_folder, "marks_chart.png")
plt.savefig(chart_path)
plt.show()

print("\nAnalysis completed successfully!")
print("Chart saved:", chart_path)