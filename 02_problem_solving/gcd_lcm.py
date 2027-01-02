a=6
b=9
while b != 0:
    rem = a % b
    a = b
    b = rem

print("GCD:", a)
a=6
b=9
for x in range(1,b+1):
    for y in range(1,a+1):
        if a*x==b*y:
            print("lcm:",a*x)
            break
    else:
        continue
    break
