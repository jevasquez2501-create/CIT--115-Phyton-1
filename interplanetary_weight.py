# Interplanetary Weights Program - ALL PLANETS

earth_weight = float(input("Enter your weight on Earth (in pounds): "))

planets = {
    "Mercury": 0.38,
    "Venus": 0.91,
    "Mars": 0.38,
    "Jupiter": 2.34,
    "Saturn": 1.06,
    "Uranus": 0.92,
    "Neptune": 1.19
}

print("\nYour weight on each planet:")
for planet, multiplier in planets.items():
    new_weight = earth_weight * multiplier
    print(f"{planet}: {new_weight:.2f} pounds")
