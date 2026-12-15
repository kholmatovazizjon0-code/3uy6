ombor = {"olma": 40, "nok": 0, "anor": 15, "uzum": 0}

tugagan = []
for nom, qoldiq in ombor.items():
    if qoldiq == 0:
        tugagan.append(nom)

print("tugagan mevalar: ", tugagan)