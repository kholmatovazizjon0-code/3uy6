ovozlar = ["Ali", "Vali", "Ali", "Aziza", "Ali"]

natija = {}
for nomzod in ovozlar:
    natija[nomzod] = natija.get(nomzod, 0) + 1

print(natija)

golib = None
eng_kop = 0
for nomzod, ovoz in natija.items():
    if ovoz > eng_kop:
        eng_kop = ovoz
        golib = nomzod

print(f"{golib} ({eng_kop} ovoz)")