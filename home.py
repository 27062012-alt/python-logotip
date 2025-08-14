i = 1
while i <= 100:
    if i == 50:
        break
    print(i)
    i += 1

print("-")

for j in range(1, 51):
    if j == 25:
        continue
    print(f"Номер текста {j}")