#Put available items here
menu = ['🍔 Cheeseburger', '🍟 Fries', '🥤 Soda', '🍦 Ice Cream', '🍪 Cookie', '🍗 Chicken Filet Ala King', '🍝 Spaghetti', '🍝 Carbonara']

#Function to get item based on its index
def get_item(x):
  return menu[x-1]

def welcome():
  print('\nWelcome to Pink Haven Cakes & Cafe!')
  print('\nChoose your order: ')

  for i, item in enumerate(menu, start=1):
    print(f' ({i}) {item}')
    # shorter way of displaying menu instead of printing manually

#(OLD CODE)Function to print Welcome message and display Menu
  #def welcome():
  #  print('\n Welcome to Pink Haven Cakes & Cafe!')
  #  print('\n Choose your order: ')
  #  print('\n (1) 🍔 Cheeseburger')
  #  print('\n (2) 🍟 Fries')
  #  print('\n (3) 🥤 Soda')
  #  print('\n (4) 🍦 Ice Cream')
  #  print('\n (5) 🍪 Cookie')

welcome()

orders = []
ordering = True

while ordering:
  order = int(input(f'\nPick your order number (1-{len(menu)}): '))
 
  if order < 1 or order > len(menu):
    print(f'Invalid number. Please pick from 1 to {len(menu)}.')
    continue

  orders.append(get_item(order))

  again = input('\nDo you want to add an additional order? (yes/no): ').lower()
  
  if again != 'yes':
    ordering = False

print(f"\nHere's your complete order: ")
for order in orders:
    print(f" - {order}")

print("\nWe will serve it to you right away. Thank you!")
