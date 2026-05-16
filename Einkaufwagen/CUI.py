from ui.Shoppingcart import Shoppingcart

def main():
    """
    Die 'main'-Funktion, mit dem der Nutzer interagiert.
    """

    shopping_cart = Shoppingcart()
    """
    Ein Objekt der Klasse 'Shoppingcart' wird generiert, um auf die Funktion dieser Klasse zu zugreifen.
    """

    while True:
        """
        Benutzerschnittstelle in der Benutzereingaben verarbeitet werden.
        
        Ablauf:
            1. Benutzeranweisungen werden mithilfe von ‘print’ in der Konsole, zum Beginn des Programms, gedruckt.
            2. Die Eingabe des Nutzers wird in der Variablen 'eingabe' gespeichert und anschließend an den match-case-Block übergeben.
            3. In dem Match-Case-Block werden dann die Funktionen aus der Klasse ‘Shoppingcart’ ausgeführt.
            4. 'while True'-Schleife läuft so lange, bis der Nutzer, das Programm über 'q' beendet.
        """
        print("Press '0' to show the products list")
        print("Press '1' to add something in your card")
        print("Press '2' to remove something of your card")
        print("Press '3' to show your card")
        print("Press '4' to clear your card")
        print("Press 'q' to Quit")
        print(">>>")

        eingabe = input()

        match eingabe:
            case "0":
                shopping_cart.showproducts()
            case "1":
                shopping_cart.add()
            case "2":
                shopping_cart.remove()
            case "3":
                shopping_cart.showcart()
            case "4":
                shopping_cart.clear()
            case "q":
                print("Quitting")
                break
            case _:
                print("Invalid input")

main()