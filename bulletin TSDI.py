print("===== BULLETIN TSDI =====")

# les données :
nom = input("entrer le nom de stagaire : ")
prenom = input("entrer le prenom de stagaire : ")
ni = int(input("entrer le numero d'inscription de stagaire : "))
ad = input("entrer l'adresse de stagaire : ")

# les modules :
t_module = ["Logiciel d'application","Installation PI","Technique de Programmation Structuree","Math applique","Metier et Formation",
           "Communication en Francais","Communication en Anglais","L'entreprise et son environnement"]
meilleur_moyenne = 0
mouvais_moyenne =20
meilleur_module = ""
mouvais_module = ""

nb_valides = 0
nb_non_valides = 0
somme_modules = 0

print("\n===== SAISIE DES NOTES =====")

for module in t_module :

    print("\nle module :", module)

    n1 = float(input("Note de controle 1 : "))
    n2 = float(input("Note de controle 2 : "))
    n3 = float(input("Note de controle 3 : "))

    moyenne = (n1 + n2 + n3) / 3
    somme_modules += moyenne

# type:0
    print(type(moyenne))

    if moyenne >= 7:
        resultat = "Valide"
        nb_valides += 1
    else:
        resultat = "Non valide"
        nb_non_valides += 1

# les meilleurs :
    if moyenne > meilleur_moyenne:
        meilleur_moyenne = moyenne
        meilleur_module = module

# les mauvais :
    if moyenne < mouvais_moyenne:
        mouvais_moyenne = moyenne
        mouvais_module = module

# pour les mettres se forme d'un tableau  :
    print(module,"\t",round(moyenne,2),"\t",resultat)

    print("Moyenne module :", round(moyenne,2))
    print("Resultat :", resultat)

# moyenne generale
mg = somme_modules / len(t_module)

# mention generale
if mg < 10:
    mention = "Faible"
elif mg < 12:
    mention = "Passable"
elif mg < 14:
    mention = "Assez bien"
elif mg < 16:
    mention = "Bien"
elif mg < 18:
    mention = "Tres bien"
else:
    mention = "Excellent"

print("\n===== bulletin =====")
print("Nom :", nom)
print("Prenom :", prenom)
print("le numero dinscription : " ,ni)
print("l'adresse est : " ,ad)
print("Moyenne generale :", round(mg,2))
print("Modules valides :", nb_valides)
print("Modules non valides :", nb_non_valides)
print("Mention generale :", mention)
print("Meilleur module :", meilleur_module)
print("Meilleure moyenne :", round(meilleur_moyenne,2))
print("Module le plus faible :", mouvais_module)
print("Plus faible moyenne :", round(mouvais_moyenne,2))

if mg >= 10:
    print("Resultat final : Admis")
else:
    print("Resultat final : Non admis")

