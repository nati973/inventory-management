import json


# Furniture class
class Furniture:
    def __init__(self, category, type, material, color, quantity):
        self.category = category 
        self.type = type 
        self.material = material  
        self.color = color  
        self.quantity = quantity  

    #I am adding this new function
    def describe(self):
        print(f'Category: {self.category}\nType: {self.type}\nMaterial: {self.material}\nColor: {self.color}\nQuantity: {self.quantity}\n')

# Inventory list to store furniture
inventory = []

def save_inventory():
    with open("inventory.json", "w") as file:
        json.dump(
            [item.__dict__ for item in inventory],
            file,
            indent=4
        )


def load_inventory():
    try:
        with open("inventory.json", "r") as file:
            items = json.load(file)
            for item in items:
                inventory.append(Furniture(**item))
    except FileNotFoundError:
        pass


# Function to add furniture to inventory
def add_furniture():
    category = input('Enter furniture category (e.g., Sofa, DiningTable, CoffeeTable, Bed, Closet, OfficeTable, Carpet): ')
    type_name = input('Enter specific type (e.g., L-shaped, 8-seats): ')
    material = input('Enter the material (e.g., Leather, Synthetic Leather, Marble, Wooden): ')
    color = input('Enter the color: ')
    
    while True:
      try:
         quantity = int(input('Enter the quantity: '))
         break
      except ValueError:
         print('Please enter a valid number.')

    
    # Create furniture object and add to inventory
    furniture = Furniture(category, type_name, material, color, quantity)
    inventory.append(furniture)
    
    print(f'{type_name} has been added to the inventory.\n')

# Function to view all items in inventory
def view_inventory():
    if not inventory:
        print('No items in the inventory.\n')
    else:
        print(" ")
        print('Current Inventory:')
        for item in inventory:
            item.describe()
    print('')

# Main menu
def main():
    load_inventory()

    name = input('Hi, please enter your name: ')
    print(f'\nHi {name}, welcome to the simple inventory management system.\n')

    while True:
        print('1. Add furniture')
        print('2. View inventory')
        print('3. Exit')

        choice = input('Enter your choice: ')
        print()

        if choice == '1':
            add_furniture()
        elif choice == '2':
            view_inventory()
        elif choice == '3':
            save_inventory()
            print('Exiting the system. Goodbye!')
            break
        else:
            print('Invalid choice. Please select 1, 2, or 3.\n')



if __name__ == "__main__":
    main()

