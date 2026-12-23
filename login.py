# Login page of Project

print('Welcome to the Login page')

username = input('enter your name:')
password = input('enter your password:')

# check if username and password is correct
if username=='Admin' and password=='password':
    print('Login succesfully')
else:
    print('Login Failed , try again')