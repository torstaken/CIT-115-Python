# Name: Deagan Magdalenski
# Assignment: Planetary Weights
# Reflection: I really liked this assignment since it is related to space and it also taught me more about formatting.
#             Struggles: The thing I struggled understanding the most was when it came to string widths in formatting,
#             when going into this assignment I was still a bit confused on string widths and spent most of the time
#             trying to understand what they did exactly.

#             Explain specifically how you used the Python formatting options to align the output?
#             I used formatting to align the all of the weight values to the right to make them easier to read since
#             their value text displayed right to left which makes their spacing look less inconsistent.

#             Share exactly three things you learned on this assignment:
#             - 1. I was confused before on the difference between a constant and leaving a variable unchange. I now know
#             that constants are better because they are designed specifically to be unchangeable and they are easier to
#             tell apart from other variables due to their naming conventions.
#             - 2. I knew about formatting when it came to decimals before taking this class, but I didn't know about
#             widths. originally I saw no difference between {:5,.2f} and {:1,.2f} then I realized after raising the 5
#             to 8 that they determine how big the string is and then replaces the spaces on the right with the input
#             value in order to line up the strings content better.
#             - 3. I didn't learn anything else besides the first two.

MERCURY_GRAV_FACTOR = 0.38
VENUS_GRAV_FACTOR = 0.91
MOON_GRAV_FACTOR = 0.165
MARS_GRAV_FACTOR = 0.38
JUPITER_GRAV_FACTOR = 2.34
SATURN_GRAV_FACTOR = 0.93
URANUS_GRAV_FACTOR = 0.92
NEPTUNE_GRAV_FACTOR = 1.12
PLUTO_GRAV_FACTOR = 0.066

sName = input("What is your name? ")
fWeight = float(input("What is your weight? "))
print(f"{sName}'s weight on each of the Solar System's planets:")
print(f"Weight on Mercury:  {fWeight*MERCURY_GRAV_FACTOR:8,.2f}")
print(f"Weight on Venus:    {fWeight*VENUS_GRAV_FACTOR:8,.2f}")
print(f"Weight on Moon:     {fWeight*MOON_GRAV_FACTOR:8,.2f}")
print(f"Weight on Mars:     {fWeight*MARS_GRAV_FACTOR:8,.2f}")
print(f"Weight on Jupiter:  {fWeight*JUPITER_GRAV_FACTOR:8,.2f}")
print(f"Weight on Saturn:   {fWeight*SATURN_GRAV_FACTOR:8,.2f}")
print(f"Weight on Uranus:   {fWeight*URANUS_GRAV_FACTOR:8,.2f}")
print(f"Weight on Neptune:  {fWeight*NEPTUNE_GRAV_FACTOR:8,.2f}")
print(f"Weight on Pluto:    {fWeight*PLUTO_GRAV_FACTOR:8,.2f}")
