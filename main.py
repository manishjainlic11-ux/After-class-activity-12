n = int(input("number: "))
b = ""

while n > 0:
    if n % 2 == 0:
        b = "0" + b
    else:
        b = "1" + b
    n = n // 2

print("binary  form is", b)