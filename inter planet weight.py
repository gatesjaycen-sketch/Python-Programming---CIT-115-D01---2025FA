# Declare named constants for each planet's surface gravity factor
MERCURY_GRAVITY = 0.38
VENUS_GRAVITY = 0.91
OUR_MOON_GRAVITY = 0.165
MARS_GRAVITY = 0.38
JUPITER_GRAVITY = 2.34
SATURN_GRAVITY = 0.93
URANUS_GRAVITY = 0.92
NEPTUNE_GRAVITY = 1.12
PLUTO_GRAVITY = 0.066

# Prompt the user for their name and Earth weight
sName = input("Please enter your name: ") 
sEarthWeight = input("Please enter your Earth weight: ")

# Convert the inputted weight from string to float
fEarthWeight = float(sEarthWeight)

# Calculate the weight on each planet
fMercuryWeight = fEarthWeight * MERCURY_GRAVITY
fVenusWeight = fEarthWeight * VENUS_GRAVITY
fOurmoonWeight = fEarthWeight * OUR_MOON_GRAVITY
fMarsWeight = fEarthWeight * MARS_GRAVITY
fJupiterWeight = fEarthWeight * JUPITER_GRAVITY
fSaturnWeight = fEarthWeight * SATURN_GRAVITY
fUranusWeight = fEarthWeight * URANUS_GRAVITY
fNeptuneWeight = fEarthWeight * NEPTUNE_GRAVITY
fPlutoWeight = fEarthWeight * PLUTO_GRAVITY

# Output results with formatting
print()
print(sName + "'s weight on the Solar System's planets:")
print(f"{'Mercury':<10}: {fMercuryWeight:10.2f}")
print(f"{'Venus':<10}: {fVenusWeight:10.2f}")
print(f"{'OurMoon':<10}: {fOurmoonWeight:10.2f}")
print(f"{'Mars':<10}: {fMarsWeight:10.2f}")
print(f"{'Jupiter':<10}: {fJupiterWeight:10.2f}")
print(f"{'Saturn':<10}: {fSaturnWeight:10.2f}")
print(f"{'Uranus':<10}: {fUranusWeight:10.2f}")
print(f"{'Neptune':<10}: {fNeptuneWeight:10.2f}")
print(f"{'Pluto':<10}: {fPlutoWeight:10.2f}")