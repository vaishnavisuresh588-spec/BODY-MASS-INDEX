import sys

# Check if both weight and height are provided as command-line arguments
if len(sys.argv) == 3:
    weight = float(sys.argv[1])
    height = float(sys.argv[2])
else:
    # Default values if not provided
    weight = 60  # in kg
    height = 1.65  # in meters
    print("No input provided. Using default values: 60 kg, 1.65 m.\n")

# Calculate BMI
bmi = weight / (height * height)

# Display results
print(f"Weight: {weight} kg")
print(f"Height: {height} m")
print(f"Calculated BMI: {bmi:.2f}")

