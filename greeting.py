last_name = input ("Tere tulemast, mis on teie perekonnanimi?:")
gender = input("Mis on teie sugu?(M/N):")
if gender == "M":
    print("Tere, härra " + last_name + "!")
elif gender == "N":
    print("Tere, proua " + last_name + "!")
else:
    print("Tere tulemast, " + last_name + "!")