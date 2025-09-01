import random

print("welcome to your password generator")

chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890/.,;:?><@#$%^&*!'

number = input('Amount of paaswords to genetrate: ')
number = int(number)

length = input('input your pasword length: ')
length = int(length)
length = int(length)

print('\nhere are your passwords:')

for pwd in range(number):
    passwords = ''
    for c in range(length):
        passwords += random.choice(chars)
    print(passwords)    
