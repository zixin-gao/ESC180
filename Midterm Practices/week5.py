count = 0

def check_password(username, password):
    global count
    while count <= 3: 
        if username == right_username and password == right_password:
            return True
        else: 
            count += 1
            check_password(input('username: '), input('password: '))
    return False

right_username = input('username: ')
right_password = input('password: ')

print("enter your password")
check_password(input('username: '), input('password: '))
