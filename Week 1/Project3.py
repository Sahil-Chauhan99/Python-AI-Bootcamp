cart = {}
purchased = []
def add_item():
    name = str(input("Enter item Name: "))
    price = int(input("Enter price of Item: "))
    cart[name] = price

def buy_item():
    name = input("Kaunsa item khareedna hai: ")
    if name in cart:
        del cart[name]
        print(f"{name} moved from cart to Purchased List")
        purchased.append(name)
    else :
        print(f"{name} cart mein nahi hai")


def show_cart():
    with open("shopping.txt", "a") as file:
        file.write("Cart Items: \n")
        for name, price in cart.items():
            file.write(f"{name} : {price}\n")

def show_purchased():
    with open("shopping.txt", "a") as file:
        file.write("Purchased Items: \n")
        for name in purchased:
            file.write(f"{name} : is purchased now!")


add_item()
add_item()
add_item()
buy_item()
show_cart()
show_purchased()
