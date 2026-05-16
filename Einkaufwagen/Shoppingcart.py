from ui.Product import Product
class Shoppingcart:
    """
    Die Einkaufswagenklasse, in der die Logik des Programms und wichtige Listen sich befinden.
    """
    def __init__(self):
        """
        Dies ist der Konstruktor. Listen werden mit ‘self’ deklariert, da sie Instanzen der Klasse sind

        Listen:
            1. Produkten-Liste mit dem Objekt 'Product' und die jeweiligen Attribute die ich in der Klasse 'Product' definiert habe.
            2. Leere Liste für den Einkaufswagen
        """
        self.products = [
            Product(1, "Apfel", 2.99),
            Product(2,"Kartoffel", 5),
            Product(3, "Birne", 6.99)
            ]
        self.cart = []

    def showproducts(self):
        """
        Mit showproducts() kann sich der Nutzer die Produkten-Liste ausgeben lassen.

        Ablauf:
            Diese Funktion iteriert über die vordefinierte Produktliste und gibt jedes Produkt
            mit seinen Details auf der Konsole aus. Dabei ruft amn die __str__-Methode für jedes Produkt auf.
        """
        print("Products: ")
        for product in self.products:
            print(product.__str__(), "\n")

    def add(self):
        """
        Der Nutzer kann, ein Produkt sowohl über den Namen als auch über die ID, in den Einkaufswagen hinzufügen.

        Ablauf:
            1. Nutzer wird aufgerufen ein Produkt über den Namen oder der ID in die Konsole einzugeben.
            2. Try-Except wird geprüft, ob die Eingabe vom Nutzer ein Name oder ID ist.
            3. Im try-Block wird, mit der äußeren if-else Bedingung überprüft, ob die Eingabe eine Zahl ist oder nicht.
            4. In der if-Bedingung 'adding.isdigit()', wird dann mit einer weiteren if-else Bedingung abgefragt,
               ob es diese ID in der Produkten-Liste vorhanden ist. Wenn dies der Fall ist, wird das Produkt in den
               Einkaufswagen hinzugefügt. Sonst wird dem Nutzer mitgeteilt, das es dieses Produkt nicht gibt.
            5. In der else-Bedingung, wird dann mit einer weiteren if-else Bedingung abgefragt,
               ob es dieser Name in der Produkten-Liste vorhanden ist. Wenn dies der Fall ist, wird das Produkt in den
               Einkaufswagen hinzugefügt. Sonst wird dem Nutzer mitgeteilt, das es dieses Produkt nicht gibt.
            6. Der execpt-Block wird nur dann ausgeführt, wenn die Eingabe kein Name oder ID ist. (z.B. die Eingabe '!!!')

        Hinweis zu Args:
            Keine weiteren Paramater sind notwendig, da sie mit 'self' auf Instanzen zugreifen, die es in der Klasse gibt,
            die Eingaben der Nutzer direkt in der Methode bearbeitet wird und man keine externen Daten als Eingabe.
        """
        adding = input("Enter the ID or Name of the product to add: ")
        try:
            if adding.isdigit():
                adding = int(adding)
                if 1 <= adding <= len(self.products):
                    a = self.products[adding - 1]
                    self.cart.append(a)
                    print(f"Product '{a.name}' added successfully.\n")
                else:
                    print("Invalid product ID! Please choose a valid ID from the product list.\n")
            else:
                product_to_add = next((p for p in self.products if p.name.lower() == adding.lower()), None)
                if product_to_add:
                    self.cart.append(product_to_add)
                    print(f"Product '{product_to_add.name}' added successfully.\n")
                else:
                    raise ValueError("Product not found!")
        except ValueError as e:
            print(f"Error: {e}. Please enter a valid product ID or name.\n")

    def remove(self):
        """
        Der Nutzer kann, ein Produkt sowohl über den Namen als auch über die ID, aus dem Einkaufswagen entfernen.

        Ablauf:
        1. Nutzer wird aufgerufen ein Produkt über den Namen oder der ID in die Konsole einzugeben.
        2. Try-Except wird geprüft, ob die Eingabe vom Nutzer ein Name oder ID ist.
        3. Im try-Block wird, mit der äußeren if-else Bedingung überprüft, ob die Eingabe eine Zahl ist oder nicht.
        4. In der if-Bedingung 'removing.isdigit()', wird dann mit einer weiteren if-else Bedingung abgefragt,
           ob es diese ID in dem Einkaufswagen vorhanden ist. Wenn dies der Fall ist, wird das Produkt aus den
           Einkaufswagen entfernt. Sonst wird dem Nutzer mitgeteilt, das es dieses Produkt, im Einkaufswagen, nicht gibt.
        5. In der else-Bedingung, wird dann mit einer weiteren if-else Bedingung abgefragt,
           ob es dieser Name in dem Einkaufswagen vorhanden ist. Wenn dies der Fall ist, wird das Produkt aus den
           Einkaufswagen entfernt. Sonst wird dem Nutzer mitgeteilt, das es dieses Produkt, im Einkaufswagen, nicht gibt.
        6. Der execpt-Block wird nur dann ausgeführt, wenn die Eingabe kein Name oder ID ist. (z.B. die Eingabe '!!!')

        Hinweis zu Args:
            Keine weiteren Paramater sind notwendig, da sie mit 'self' auf Instanzen zugreifen, die es in der Klasse gibt,
            die Eingaben der Nutzer direkt in der Methode bearbeitet wird und man keine externen Daten als Eingabe.
        """
        removing = input("Enter the ID or Name of the product to remove: ")
        try:
            if removing.isdigit():
                removing = int(removing)
                if 1 <= removing <= len(self.products):
                    product = self.products[removing - 1]
                    self.cart.remove(product)
                    print(f"Product '{product}' removed successfully.\n")
                else:
                    print("Invalid product ID! Please choose a valid ID from the product list.\n")
            else:
                product_to_remove = next((p for p in self.cart if p.name.lower() == removing.lower()), None)
                if product_to_remove:
                    self.cart.remove(product_to_remove)
                    print(f"Product '{product_to_remove.name}' removed successfully.\n")
                else:
                    raise ValueError("Product not found!")
        except ValueError as e:
            print(f"Error: {e}. Please enter a valid product ID or name.\n")

    def showcart(self):
        """
        In dieser Funktion wird dem Nutzer die Produkte im Einkaufswagen angezeigt.

        Ablauf:
            Diese Funktion iteriert durch den Einkaufswagen und gibt jedes Produkt
            mit seinen Details auf der Konsole aus. Dabei ruft amn die __str__-Methode für jedes Produkt auf.
        """
        if len(self.cart) != 0:
            for product in self.cart:
                print(product.__str__(),"\n")
        else:
            print("Your shopping card is empty.\n")


    def clear(self):
        """
        Mit dieser Funktion kann der Nutzer, den Einkaufswagen leeren.

        Ablauf:
            Mit der Funktion clear(), wird die Einkaufswagen-Liste geleert.
        """
        self.cart.clear()
        print("Your shopping card has been cleared.\n")