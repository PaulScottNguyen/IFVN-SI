"""
###############################################
# Program: utf8_experiment.py                 #
# Author: Quoc Bao Nguyen                     #
# Date created: JAN 1 2027                    #
# Last modified date: JAN 1 2027              #
# Last modified by: Quoc Bao Nguyen           #
###############################################
"""
text = "Hello World! 😀"

encoded = text.encode("utf-8")

print("Original text:", text)
print("Encoded bytes:", encoded)
print("Byte values:", list(encoded))
print("Number of bytes:", len(encoded))
print("Number of Python characters:", len(text))