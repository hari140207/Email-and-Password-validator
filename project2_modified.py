email  = input(("Enter your email:\n"))
password = input(("Enter your password:\n"))
valid = True
#clear the blank spaces
email = email.strip()
#email cannot be empty
if email == "":
    print("Email cannot be empty")
    valid = False
#email must contain "." and "@"
if not  ("." in email and "@" in email):
    print("email must contain . and @")
    valid = False
#email must only have one @
if email.count("@") != 1:
    print('email must only contain one "@"')
    valid =False
#email must end with .com ,.net , .org
if not email.endswith((".com",".org",".net")):
    print("email must end witn .net,.com.,.org")
    valid = False
#email must not be greater than 254 characters
if len(email) > 254 :
    print("email must not be greater than 254 characters")
    valid  = False
#email must start and end with character or digit
#email must start and end with character or digit
if email != "":
    if not (email[0].isalnum() and email[-1].isalnum()):
        print("email must start and end with character or digit")
        valid = False
if valid :
    print("Email is valid")

#password must not contain empty spaces
password = password.strip()
#password must not be empty
if password == "":
    print("Password cannot be empty")
    valid = False

#password must be atleast 8 characters
if len(password) < 8:
    print("password must be atleast 8 characters")
    valid = False
#password must not be same as email
if password == email:
    print("password must not be same as email")
    valid = False
#password must start and end with characters or digits
if password != "":
   if not( password[0].isalnum() and password[-1].isalnum()):
     print("password must start and end with characters or digits")
     valid = False
#password must contain one uppercase
if not any(char.isupper() for char in password):
    print("password must contain one uppercase")
    valid = False
#password must contain one lowercase
if not any(char.islower() for char in password):
    print("password must contain one lowercase")
    valid = False
if valid :
    print("password is valid")