def test_login(user, password):
    if user == "admin" and password == "1234":
        print("Success")
    else:
        print("Fail")

test_login("admin", "12345")
test_login("user", "0000")
