goal = 2000
water_intake = int(input ("Mitu klaasi vett olete te täna joonud?"))
water_amount = (water_intake*250/goal) * 100


if water_amount < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif water_amount < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")