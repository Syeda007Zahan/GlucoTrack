import matplotlib.pyplot as plt
import csv
print("Welcome to GlucoTrack!")
print("Blood Glucose Monitoring System")
print("Your glucose data will be analyzed here.")
morning_glucose=5.8
evening_glucose=6.2
print(morning_glucose)
print(evening_glucose)
print(type(morning_glucose))
is_fasting = True
print(is_fasting)
print(type(is_fasting))
reading_context = "Fasting"
print(reading_context)
print(type(reading_context))
glucose_readings = [5.8, 6.2, 5.5, 7.1, 4.9]
print(glucose_readings)
glucose_readings.append(6.0)
print(glucose_readings)
print(len(glucose_readings))
def welcome_message():
    print("Welcome to GlucoTrack!")

welcome_message()


def show_glucose(reading):
    print("Your Glucose reading is:", reading)

show_glucose(5.8)
show_glucose(6.2)
show_glucose(5.5)
show_glucose(7.1)
show_glucose(4.9)
show_glucose(6.0)

def calculate_average(readings):
    return sum(readings)/len(readings)


def save_readings(readings):
    with open("glucose_readings.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Glucose Reading"])
        for reading in readings:
            writer.writerow([reading])

def load_readings():
    readings = []
    with open("glucose_readings.csv","r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            readings.append(float(row[0]))

    return readings




glucose_values = load_readings()

average = calculate_average(glucose_values)

print("Average glucose:", round(average,2))

print("Individual glucose readings:")
for reading in glucose_values:
    print(reading)

print ("Glucose reading check:")
reading = 7.0
if reading > 7.0:
    print("Above example threshold")
elif reading == 7.0:
    print("Equal to example threshold")
else:
    print("Below example threshold")

try:
    reading = float(input("Enter your glucose reading:"))
    print("You entered:", reading)
    print("Data type:", type(reading))

    glucose_values.append(reading)
    save_readings(glucose_values)    
    print("Updated readings:", glucose_values)
    average = sum(glucose_values) /len(glucose_values)
    print("New average:", round(average, 2))

except ValueError:
    print("Invalid Input! Please enter a number.")
plt.plot(glucose_values, marker="o")
plt.title("Glucose Readings")
plt.xlabel("Reading Number")
plt.ylabel("Glucose Level")
plt.grid(True)
plt.show()