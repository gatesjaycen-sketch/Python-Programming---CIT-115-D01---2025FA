sQuote = "Python is a great programming language"

print("1.", sQuote[2:])
print("2.", sQuote[2:5])
print("3.", sQuote.isupper())
print("4.", len(sQuote))
print("5.", sQuote.upper())
print("6.", sQuote.lower())
print("7.", sQuote.index("great"))
print("8.", sQuote[8])
print("9.", sQuote.find("Dan"))
print("10.", sQuote == "Brian")
print("11.", sQuote.replace("a", "@"))
print("12.", sQuote == "Python")
print("13.", sQuote.lower().endswith("Age"))
print("14.", sQuote[:9])
print("15.", sQuote.rfind("a"))

sQuote2 = "Python"
print("16.", sQuote2[::-1])
print("17.", sQuote2 + "is awesome!")
print("18.", sQuote2[-4:])
print("19.", sQuote2[-4:-2])

sQuote3 = "-->Python<--"
print("20.", sQuote3.strip("-"))