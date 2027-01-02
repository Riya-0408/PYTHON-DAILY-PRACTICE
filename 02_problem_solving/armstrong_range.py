count = 0

for num in range(1, 501):
    temp = num
    digits = 0

    while temp > 0:
        digits = digits + 1
        temp = temp // 10

    temp = num
    sum = 0

    while temp > 0:
        rem = temp % 10
        sum = sum + rem ** digits
        temp = temp // 10

    if sum == num:
        print(num)
        count = count + 1

print("Total Armstrong numbers:", count)
