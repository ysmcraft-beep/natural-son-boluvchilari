try:
    n = int(input("Natural son kiriting: "))
except ValueError:
    print("Xato: natural son kiriting.")
    raise SystemExit(1)

if n <= 0:
    print("Xato: natural son 1 yoki undan katta bo‘lishi kerak.")
    raise SystemExit(1)

boluvchilar = [son for son in range(1, n + 1) if n % son == 0]

print("Bo‘luvchilari:", *boluvchilar)
print(f"Bo‘luvchilar soni: {len(boluvchilar)}")
