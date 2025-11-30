print('Welcome to the tip calculator!')
total = int(input('What was the total bill? $'))
print('How much tip would you like to give?')
tip = int(input(f'{10}, {12}, or {15}? '))
people = int(input('How many people to split the bill? '))
share = total * (tip / 100 + 1) / people
print('Each person should pay: $' + str(round(share, 2)))
