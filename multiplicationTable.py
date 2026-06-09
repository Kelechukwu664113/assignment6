"""
1.i first of all gave a range for the number(2,13) i want to multiply
ii.i loop through those range to get each number
2.i created a product of range (1 to 13)
3.then i looped through each product number.
4.then i multiplied the number and the product and printed out result

"""


for number in range(2, 13):
    print(f"\nMultiple  of {number}")

    for product in range(1, 13):
        print(f"{number} x {product} = {number * product}")