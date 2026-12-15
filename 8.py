menyu = {"choy": 5000, "somsa": 8000, "palov": 30000}
savat = {"choy": 2, "somsa": 3}

jami = 0
for taom, soni in savat.items():
    jami += menyu[taom] * soni

print("umumiy summa: ", jami)