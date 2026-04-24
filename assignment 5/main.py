# Method 1: import full module
import math_utils

print("Using import math_utils:")
print("Addition:", math_utils.add(10, 5))
print("Subtraction:", math_utils.subtract(10, 5))

# Method 2: import specific function
from math_utils import square

print("\nUsing from math_utils import square:")
print("Square:", square(4))

# task 2
import string_utils

text = "python module assignment"

print("Capitalized Text:", string_utils.capitalize_words(text))
print("Reversed Text:", string_utils.reverse_string(text))
print("Word Count:", string_utils.word_count(text))

#task 4


import shop_package.discount as disc
from shop_package.billing import calculate_total

print("Discounted Price:", disc.apply_discount(1000, 10))
print("Flat Discount Price:", disc.flat_discount(1000))

print("Total Bill:", calculate_total([100, 200, 300]))
