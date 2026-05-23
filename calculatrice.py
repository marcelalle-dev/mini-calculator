def addition(a, b):
    """Additionne deux nombres"""
    return a + b

def soustraction(a, b):
    """Soustrait deux nombres"""
    return a - b

def multiplication(a, b):
    """Multiplie deux nombres"""
    return a * b

def division(a, b):
    """Divise deux nombres"""
    if b == 0:
        return "Erreur : Division par zéro!"
    return a / b

def calculatrice():
    """Fonction principale de la calculatrice"""
    print("=== CALCULATRICE ===")
    print("Opérations disponibles:")
    print("1. Addition (+)")
    print("2. Soustraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Quitter")
    print("====================\n")
    
    while True:
        choix = input("Choisissez une opération (1/2/3/4/5): ").strip()
        
        if choix == '5':
            print("Au revoir! 👋")
            break
        
        if choix not in ['1', '2', '3', '4']:
            print("Choix invalide. Veuillez réessayer.\n")
            continue
        
        try:
            num1 = float(input("Entrez le premier nombre: "))
            num2 = float(input("Entrez le deuxième nombre: "))
            
            if choix == '1':
                resultat = addition(num1, num2)
                print(f"Résultat: {num1} + {num2} = {resultat}\n")
            elif choix == '2':
                resultat = soustraction(num1, num2)
                print(f"Résultat: {num1} - {num2} = {resultat}\n")
            elif choix == '3':
                resultat = multiplication(num1, num2)
                print(f"Résultat: {num1} × {num2} = {resultat}\n")
            elif choix == '4':
                resultat = division(num1, num2)
                print(f"Résultat: {num1} ÷ {num2} = {resultat}\n")
        
        except ValueError:
            print("Erreur : Veuillez entrer des nombres valides.\n")

# Lancer la calculatrice
if __name__ == "__main__":
    calculatrice()
