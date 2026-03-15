from product import Product
from menu import Menu

def addProduct():
    """Prompt the user for product details and return a new Product instance."""
    return Product(Menu.askName(), Menu.askPrice(), Menu.askAmount())

myProducts = []
while True:
    if Menu.show() == "0":
        break
    else:
        myProducts.append(addProduct())

for item in myProducts:
    print(item)
