"""
Simple unit tests for caesar_cipher.py
Run with: python test_caesar_cipher.py
"""

from caesar_cipher import encrypt, decrypt


def test_basic_encrypt():
    assert encrypt("A", 3) == "D"
    assert encrypt("Y", 3) == "B"          # wraparound check
    assert encrypt("HELLO", 3) == "KHOOR"


def test_basic_decrypt():
    assert decrypt("D", 3) == "A"
    assert decrypt("B", 3) == "Y"
    assert decrypt("KHOOR", 3) == "HELLO"


def test_lowercase():
    assert encrypt("hello", 5) == "mjqqt"
    assert decrypt("mjqqt", 5) == "hello"


def test_mixed_case_and_punctuation():
    msg = "Hello, World! 123"
    enc = encrypt(msg, 7)
    assert decrypt(enc, 7) == msg
    assert "123" in enc          # digits untouched
    assert "," in enc and "!" in enc


def test_negative_and_large_shift():
    assert encrypt("A", -1) == "Z"
    assert encrypt("A", 27) == "B"       # 27 % 26 == 1


def test_round_trip_random_shift():
    msg = "The quick brown fox jumps over the lazy dog."
    for shift in range(0, 26):
        assert decrypt(encrypt(msg, shift), shift) == msg


if __name__ == "__main__":
    tests = [
        test_basic_encrypt,
        test_basic_decrypt,
        test_lowercase,
        test_mixed_case_and_punctuation,
        test_negative_and_large_shift,
        test_round_trip_random_shift,
    ]
    for t in tests:
        t()
        print(f"✅ {t.__name__} passed")
    print("\nAll tests passed!")
