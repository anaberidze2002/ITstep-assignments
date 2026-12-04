class User:
    def __init__(self, name: str, lastname: str, age: int, username: str, password: str):
        self.name = name
        self.lastname = lastname
        self.age = age
        self.username = username
        self.password = password

def password_validator(user: User):
    pwd = user.password

    if len(pwd) < 8:
        return False

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    special_chars = "!@#$%^&*()"

    for char in pwd:
        if pwd.count(char) > 2:
            return False
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in special_chars:
            has_special = True

    if not (has_upper and has_lower and has_digit and has_special):
        return False

    pwd_lower = pwd.lower()
    if user.name.lower() in pwd_lower:
        return False
    if user.lastname.lower() in pwd_lower:
        return False
    if str(user.age) in pwd:
        return False

    return True
