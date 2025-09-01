# define the menu of restaurant
menu={
    'Pizza':250,
    'Pasta':130,
    'Burger':330,
    'Salad':50,
    'Coffee':100,
}

# Greet
print("welcome to prime restaurant")
print("pizza: RS250\npasta: RS130\nBurger: RS330\nSalad: RS50\nCoffee: RS100 ")

order_total = 0
# 80 + 70 = 150

item_1 = input("Enter the name of item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"your item {item_1} has been added to your order")

else:
    print(f"ordered item {item_1} is not available yet!")
    another_order = input("enter")    