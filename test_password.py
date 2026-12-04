import pytest
from password import User, password_validator

@pytest.fixture
def sample_user():
    return User("Nino", "Giorgadze", 25, "nino_giorgadze", "Strong@1Password")

def test_1(sample_user):
    assert password_validator(sample_user) is True

def test_2(sample_user):
    sample_user.password = "Ab1!cd2@"
    assert password_validator(sample_user) is True

def test_3(sample_user):
    sample_user.password = "Aabb11!!"
    assert password_validator(sample_user) is True

def test_4(sample_user):
    sample_user.password = "ValidPass1!"
    assert password_validator(sample_user) is True

def test_5(sample_user):
    sample_user.password = "ValidPass1@"
    assert password_validator(sample_user) is True

def test_6(sample_user):
    sample_user.password = "ValidPass1#"
    assert password_validator(sample_user) is True

def test_7(sample_user):
    sample_user.password = "ValidPass1$"
    assert password_validator(sample_user) is True

def test_8(sample_user):
    sample_user.password = "ValidPass1%"
    assert password_validator(sample_user) is True

def test_9(sample_user):
    sample_user.password = "Valid^Pass1&"
    assert password_validator(sample_user) is True

def test_10(sample_user):
    sample_user.password = "Valid*Pass(1)"
    assert password_validator(sample_user) is True

def test_11(sample_user):
    sample_user.password = ""
    assert password_validator(sample_user) is False

def test_12(sample_user):
    sample_user.password = "Ab1!cd2"
    assert password_validator(sample_user) is False

def test_13(sample_user):
    sample_user.password = "A1!a"
    assert password_validator(sample_user) is False

def test_14(sample_user):
    sample_user.password = "weakpass1!"
    assert password_validator(sample_user) is False

def test_15(sample_user):
    sample_user.password = "STRONGPASS1!"
    assert password_validator(sample_user) is False

def test_16(sample_user):
    sample_user.password = "NoDigitPass!"
    assert password_validator(sample_user) is False

def test_17(sample_user):
    sample_user.password = "NoSpecial123"
    assert password_validator(sample_user) is False

def test_18(sample_user):
    sample_user.password = "Invalid_Pass1"
    assert password_validator(sample_user) is False

def test_19(sample_user):
    sample_user.password = "Invalid?Pass1"
    assert password_validator(sample_user) is False

def test_20(sample_user):
    sample_user.password = "   !@#$   "
    assert password_validator(sample_user) is False

def test_21(sample_user):
    sample_user.password = "Paaass1!"
    assert password_validator(sample_user) is False

def test_22(sample_user):
    sample_user.password = "PPPass1!"
    assert password_validator(sample_user) is False

def test_23(sample_user):
    sample_user.password = "Pass111!"
    assert password_validator(sample_user) is False

def test_24(sample_user):
    sample_user.password = "Pass1!!!"
    assert password_validator(sample_user) is False

def test_25(sample_user):
    sample_user.password = "Nino12!"
    assert password_validator(sample_user) is False

def test_26(sample_user):
    sample_user.password = "My_nino1!"
    assert password_validator(sample_user) is False

def test_27(sample_user):
    sample_user.password = "Giorgadze1!"
    assert password_validator(sample_user) is False

def test_28(sample_user):
    sample_user.password = "xGIORGADZEx1!"
    assert password_validator(sample_user) is False

def test_29(sample_user):
    sample_user.password = "StrongPass25!"
    assert password_validator(sample_user) is False

def test_30(sample_user):
    sample_user.password = "Nino25!"
    assert password_validator(sample_user) is False
