import math

# 1. Input the angle in degrees
degree_angle = float(input("Enter angle in degrees: "))

# 2. Convert degrees to radians (math functions use radians)
radians = math.radians(degree_angle)

# 3. Calculate values
sin_val = math.sin(radians)
cos_val = math.cos(radians)
tan_val = math.tan(radians)

print(f"Sin: {sin_val:.4f}")
print(f"Cos: {cos_val:.4f}")
print(f"Tan: {tan_val:.4f}")
