class Product:
    """Represents a product with a name, price, and amount."""

    def __init__(self, name: str, price: float, amount: int):
        """
        Initialize a Product instance.

        Args:
            name: The product name.
            price: The product price.
            amount: The product quantity in stock.
        """
        self.name = name
        self.price = price
        self.amount = amount

    def __str__(self):
        """Return a formatted string representation of the product."""
        return  f"Produto: {self.name} | Preço: {self.price} | Quantidade: {self.amount}"

