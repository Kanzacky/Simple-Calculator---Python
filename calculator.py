print("Kalkulator Sederhana")
print("Operasi: +, -, *, /")

angka1 = float(input("Masukkan angka pertama: "))
operator = input("Masukkan operator: ")
angka2 = float(input("Masukkan angka kedua: "))

if operator == '+':
    hasil = angka1 + angka2
elif operator == '-':
    hasil = angka1 - angka2
elif operator == '*':
    hasil = angka1 * angka2
elif operator == '/':
    if angka2 == 0:
        hasil = "Error: Pembagian dengan nol"
    else:
        hasil = angka1 / angka2
else:
    hasil = "Operator tidak valid"

print(f"Hasil: {hasil}")