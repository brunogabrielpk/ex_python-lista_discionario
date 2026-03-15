class Menu:
    """Handles user interaction for the product registration system."""

    def show():
        """Display the main menu and return the user's chosen option."""
        print("\n1 - Register product")
        print("0 - Exit")
        return input("Choose an option: ")

    def askName():
        """Prompt the user for the product name and return it."""
        return input("Nome do produto:\n ")

    def askPrice():
        """Prompt the user for the product price and return it."""
        return input("Preço do produto:\n ")

    def askAmount():
        """Prompt the user for the product quantity and return it."""
        return input("Quantidade do produto:\n ")
        
