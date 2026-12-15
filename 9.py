matn = "assalom"

sanoq = {}
for harf in matn:
    if harf in sanoq:
        sanoq[harf] += 1
    else:
        sanoq[harf] = 1

print(sanoq)