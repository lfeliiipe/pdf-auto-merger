from project import VALID_OPTIONS, is_valid_option

def test_is_valid_option():
    assert is_valid_option("1") == True
    assert is_valid_option("2") == True
    assert is_valid_option("one") == False
    assert is_valid_option("0") == False
    assert is_valid_option("") == False
    assert is_valid_option(1) == False
    assert is_valid_option(2) == False

