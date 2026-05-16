class Product:
    """
    Die Produktklasse ist dafür da, ein Objekt von dem Typ 'Product' erstellen zu können und diesen Eingenschaften zuweisen können.
    """
    def __init__(self, nummer, name, preis):
        """
        In diesem Konstruktor werden die Attribute von 'Product' definiert.
        """
        self.name = name
        self.nummer = nummer
        self.preis = preis

    def __str__(self):
        """
        In dieser Funktion, werden die Attrubte ausgelsen, wenn diese aufgerufen wird.
        """
        return f"(ID: {self.nummer}) - {self.name} - {self.preis}€"