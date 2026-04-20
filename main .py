from generator import generate_password
from checker import check_complexity

def menu():
    print("\n--- Password Security Tool ---")
    print("1. Générer un mot de passe")
    print("2. Tester un mot de passe")
    print("3. Quitter")
    return input("Choix : ")

def main():
    while True:
        choice = menu()
        if choice == '1':
            pwd = generate_password()
            print(f"Mot de passe généré : {pwd}")
        elif choice == '2':
            pwd = input("Entrez le mot de passe à tester : ")
            level, tips = check_complexity(pwd)
            print(f"Niveau : {level}")
            for tip in tips: print(f"- {tip}")
        elif choice == '3':
            break

if __name__ == "__main__":
    main()
