import random
letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m',
           'n','o','p','q','r','s','t','u','v','w','x','y','z',
           'A','B','C','D','E','F','G','H','I','J','K','L','M',
           'N','O','P','Q','R','S','T','U','V','W','X','Y','Z']

digits = ['0','1','2','3','4','5','6','7','8','9']

symbols = ['!','@','#','$','%','^','&','*', '(', ')']

print("Welcome to the PyPassword Generator!")

letters_number = int(input("Enter the number of letters you want for your password: \n"))
digits_count = int(input("Enter the number of digits you want for your password: \n"))
symbols_count = int(input("Enter the number of symbols you want for your password: \n"))


# Based on the request of the user I will give them a password. Letters - digits - symbols



suggested_letters = random.sample(letters, letters_number)
suggessted_digits = random.sample(digits, digits_count)
suggested_symbols = random.sample(symbols, symbols_count)

suggested_password = suggested_letters + suggessted_digits + suggested_symbols
random.shuffle(suggested_password)
suggested_password = "".join(suggested_password)
print(f"Your generated password is: {suggested_password}")
