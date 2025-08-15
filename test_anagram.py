
from anagram import is_anagram

def test_anagram_1():
    assert is_anagram("foo","oof") == True

def test_anagram_2():
    assert is_anagram("foo","bar") == False

test_anagram_1()

test_anagram_2()
