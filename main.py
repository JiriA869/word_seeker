from utils import seek_substring_in_text

"""
This program determines whether the inputted text contains the required text string
"""

inputted_text = input("Input text string:\n")
result = seek_substring_in_text("itnetwork", inputted_text)
print(result)