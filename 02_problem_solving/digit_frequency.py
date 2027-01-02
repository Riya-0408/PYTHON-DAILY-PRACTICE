```python
num = int(input("Enter a number: "))

temp = num
seen = []

while temp > 0:
    digit = temp % 10

    if digit not in seen:
        count = 0
        check = num

        while check > 0:
            rem = check % 10

            if rem == digit:
                count = count + 1

            check = check // 10

        print(digit, "occurs", count, "times")
        seen.append(digit)

    temp = temp // 10
```
