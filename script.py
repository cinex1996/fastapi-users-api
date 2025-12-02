

def main(password):
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isspace() for c in password)
    if has_lower and has_upper and has_digit and has_special and len(password) >= 8:
        print("Hasło jest silne")
    else:
        print("Hasło jest słabe")
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main("M@r!anna1234")

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
