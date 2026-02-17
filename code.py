import pandas as pd
import math

data_frame = pd.read_csv("dataaa.csv", encoding="latin1")

# Detect NO2 column
column_used = None
for c in data_frame.columns:
    if "no2" in str(c).lower():
        column_used = c
        break

if column_used is None:
    raise ValueError("NO2 column not found")

# Clean NO2 values
no2_data_clean = data_frame[column_used].dropna().values
print("Sample NO2 values:", no2_data_clean[:5])

# Roll number and constants
roll_number = 102303545

a_value = 0.05 * (roll_number % 7)
b_value = 0.3 * ((roll_number % 5) + 1)

# Transform x to z
z_values = []

for x in no2_data_clean:
    z_calc = x + a_value * math.sin(b_value * x)
    z_values.append(z_calc)

# Mean calculation
total_points = len(z_values)

sum_z = 0
for val in z_values:
    sum_z += val
mu_value = sum_z / total_points

# Variance calculation
sq_diff_sum = 0
for val in z_values:
    diff = val - mu_value
    sq_diff_sum += diff * diff
variance_value = sq_diff_sum / total_points

# PDF parameters
lambda_value = 1 / (2 * variance_value)
c_value = math.sqrt(lambda_value / math.pi)

# Display results
print("\nFINAL PARAMETERS")
print("mu =", mu_value)
print("lambda =", lambda_value)
print("c =", c_value)


result_table = pd.DataFrame({
    "roll_number": [roll_number],
    "ar": [a_value],
    "br": [b_value],
    "mu": [mu_value],
    "lambda": [lambda_value],
    "c": [c_value]
})

result_table.to_csv("pdf_parameters_result.csv", index=False)

print("\nResults saved to 'pdf_parameters_result.csv'")
