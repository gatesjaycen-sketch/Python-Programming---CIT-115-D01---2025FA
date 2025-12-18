# Welcome message
print("Jaycen's temp converter.")

# Prompt for temperature input
fltTempInput = float(input("Enter the temperature: "))

# Prompt for temperature unit
strTempType = input("Is the temperature in (F)ahrenheit or (C)elsius? Enter F or C: ").strip().lower()

# Process input
if strTempType != 'f' and strTempType != 'c':
    print("Enter a F or C")
    exit()
if strTempType == 'f':
    if fltTempInput > 212:
        print("Temp can not be > 212")
    else:
        fltCelsius = (5.0 / 9) * (fltTempInput - 32)
        print("The Celsius equivalent is: {:.1f}".format(fltCelsius))
else:  # Celsius input
    if fltTempInput > 100:
        print("Temp can not be > 100")
    else:
        fltFahrenheit = ((9.0 / 5.0) * fltTempInput) + 32
        print("The Fahrenheit equivalent is: {:.1f}".format(fltFahrenheit))