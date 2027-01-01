"""
###############################################
# Program: vocabulary.py                      #
# Author: Quoc Bao Nguyen                     #
# Date created: JAN 1 2027                    #
# Last modified date: JAN 1 2027              #
# Last modified by: Quoc Bao Nguyen           #
###############################################
"""

def build_byte_vocabulary():
    vocab = {}
    for i in range(256):
        vocab[bytes([i])] = i
    return vocab

"""
def main():
    vocab = build_byte_vocabulary()
    print(vocab)

if __name__ == "__main__":
    main()
"""