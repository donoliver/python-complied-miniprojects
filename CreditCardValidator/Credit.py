"""
1. remove any '-' or ' '
2. add all digits in the odd places from right to left
3. double every second digit from right to left
( if the result is a two-digit number, add the two-digit number together
to get a single digit)
4. sum the totals of steps 2 and 3
5. and if the sum is divisible by 10, the credit card is valid
"""

sum_odd_digits = 0
sum_even_digits = 0
total = 0

# step one accept some user input
card_number = input("Enter a credit card: ")
card_number = card_number.replace("-","")
card_number = card_number.replace(" ", "")
card_number = card_number[::-1]

#step two
for x in card_number[::2]:
    sum_odd_digits += int(x)

#step three
for x in card_number[1::2]:
    x = int(x) * 2
    if x >= 10:
        sum_even_digits += ( 1 + (x % 10))
    else:
        sum_even_digits += x

#step four
total = sum_odd_digits + sum_even_digits

#step five
if total % 10 == 0:
    print("VALID CARD")
else:
    print("INVALID CARD")

