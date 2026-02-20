# main.py

import math_utils
from math_utils import square

import string_utils

import shop_package.discount as disc
from shop_package.billing import calculate_total

def main():
    print("=== Math Utils ===")
    print("Add:", math_utils.add(10, 5))
    print("Subtract:", math_utils.subtract(10, 5))
    print("Square:", square(4))

    print("\n=== String Utils ===")
    text = "hello python modules"
    print("Capitalized:", string_utils.capitalize_words(text))
    print("Reversed:", string_utils.reverse_string(text))
    print("Word Count:", string_utils.word_count(text))

    print("\n=== Shop Package ===")
    print("Apply Discount:", disc.apply_discount(1000, 10))
    print("Flat Discount:", disc.flat_discount(500))
    print("Calculate Total:", calculate_total([100, 200, 300]))

if __name__ == "__main__":
    main()
