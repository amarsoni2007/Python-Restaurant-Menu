menu={
    "Burger":100,
    "noodles":160,
    "pizza":200,
    "frech_fries":150
}

print("Restorant menu")

for item,price in menu.items():
    print(f"{item}:${price}")

select= input("enter the choice :\n")
if select in menu:
    print(f"your selected item:{select}")
    print(f"price:$.{menu[select]}")

else:
    print("sorry! item not available.")