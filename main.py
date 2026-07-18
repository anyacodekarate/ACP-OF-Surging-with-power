
num = int(input("Enter a number: "))

if num > 0 and (num & (num - 1)) == 0:
    print(num, "is a Power of 2")
else:
    print(num, "is NOT a Power of 2")

if num > 0 and (num & (num - 1)) == 0 and (num - 1) % 3 == 0:
    print(num, "is a Power of 4")
else:
    print(num, "is NOT a Power of 4")

temp = num
while temp > 1 and temp % 8 == 0:
    temp //= 8

if temp == 1:
    print(num, "is a Power of 8")
else:
    print(num, "is NOT a Power of 8")

print("After removing rightmost set bit:", num & (num - 1))

base = int(input("Enter base: "))
power = int(input("Enter power: "))

result = 1
while power > 0:
    if power & 1:
        result *= base
    base *= base
    power >>= 1

print("Result:", result)