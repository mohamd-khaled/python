credit = input("enter the credit card number ")
credit = credit.replace("-", "").replace(" ", "")

reversed_credit = credit[::-1]
odd_digit_sum = 0
even_digit_sum = 0
total = 0

for odd in reversed_credit[::2]:
    odd_digit_sum += int(odd)
for even in reversed_credit[1::2]:
    even = int(even) * 2
    if even > 9:
        even_digit_sum += (1 + (even % 10))
    else:
        even_digit_sum += even

total = odd_digit_sum + even_digit_sum


if total % 10 == 0:
    print("VALID")
else:
    print("INVALID")