"""
###############################################
# Program: test_vocabulary.py                 #
# Author: Quoc Bao Nguyen                     #
# Date created: JAN 1 2027                    #
# Last modified date: JAN 1 2027              #
# Last modified by: Quoc Bao Nguyen           #
###############################################
"""
from ifvn_si.tokenizer.vocabulary import build_byte_vocabulary

class TestVocabulary():
    def test_vocabulary_size(self):
        vocab = build_byte_vocabulary()
        print("Vocabulary size:", len(vocab))
        assert len(vocab) == 256

    def test_first_byte(self):
        vocab = build_byte_vocabulary()
        print("First byte:", vocab[0])
        assert vocab[0] == 0

    def test_last_byte(self):
        vocab = build_byte_vocabulary()
        print("Last byte:", vocab[255])
        assert vocab[255] == 255

    def test_unique_tokens(self):
        vocab = build_byte_vocabulary()
        print("Unique token IDs:", len(set(vocab.values())))
        assert len(set(vocab.values())) == 256

    def test_all_byte_values_exist(self):
        vocab = build_byte_vocabulary()
        print("Exist IDs:", set(vocab.keys()))
        assert set(vocab.keys()) == set(range(256))

def main():

    test = TestVocabulary()

    test.test_vocabulary_size()
    test.test_first_byte()
    test.test_last_byte()
    test.test_unique_tokens()
    test.test_all_byte_values_exist()

if __name__ == "__main__":
    main()