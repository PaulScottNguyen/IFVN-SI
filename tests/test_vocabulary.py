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
        print("First byte:", vocab[b'\x00'])
        assert vocab[b'\x00'] == 0

    def test_last_byte(self):
        vocab = build_byte_vocabulary()
        print("Last byte:", vocab[b'\xff'])
        assert vocab[b'\xff'] == 255

    def test_unique_tokens(self):
        vocab = build_byte_vocabulary()
        print("Unique token IDs:", len(set(vocab.values())))
        assert len(set(vocab.values())) == 256

    def test_all_byte_values_exist(self):
        vocab = build_byte_vocabulary()
        expected_bytes = {bytes([i]) for i in range(256)}
        print("Existing byte tokens:", len(vocab.keys()))
        assert set(vocab.keys()) == expected_bytes

    def test_key_types(self):
        vocab = build_byte_vocabulary()
        assert all(isinstance(key, bytes) for key in vocab.keys())

    def test_key_lengths(self):
        vocab = build_byte_vocabulary()
        assert all(len(key) == 1 for key in vocab.keys())

def main():
    test = TestVocabulary()

    test.test_vocabulary_size()
    test.test_first_byte()
    test.test_last_byte()
    test.test_unique_tokens()
    test.test_all_byte_values_exist()
    test.test_key_types()
    test.test_key_lengths()

if __name__ == "__main__":
    main()