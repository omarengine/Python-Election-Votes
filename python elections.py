def CreationElections(elections):
    while True:
        candidat = input("Entrez le nom du candidat (ou laissez vide pour arrêter) : ").strip()
        if candidat == "":
            break

        if candidat not in elections:
            elections[candidat] = []

        while True:
            electeur = input("Entrez le nom de l'électeur (ou laissez vide pour arrêter) : ").strip()
            if electeur == "":
                break

            nb_votes = int(input("Entrez le nombre de votes pour " + electeur + " : "))
            elections[candidat].append((electeur, nb_votes))


def AfficherResultats(elections):
    print("Résultats des élections")
    for candidat, votes_liste in elections.items():
        total = 0
        electeurs = []
        for nom, nb in votes_liste:
            total += nb
            electeurs.append(nom)
        print(candidat, ":", total, "votes")
        print("Électeurs :", electeurs)


def CandidatMaxVotes(elections):
    if not elections:
        return []

    max_votes = 0
    for votes_liste in elections.values():
        total = 0
        for _, nb in votes_liste:
            total += nb
        if total > max_votes:
            max_votes = total

    gagnants = []
    for candidat, votes_liste in elections.items():
        total = 0
        for _, nb in votes_liste:
            total += nb
        if total == max_votes:
            gagnants.append(candidat)

    return gagnants


def ElecteursDistincts(elections):
    distincts = []
    for votes_liste in elections.values():
        for nom, _ in votes_liste:
            if nom not in distincts:
                distincts.append(nom)
    return distincts


def AnnulerVote(elections, candidat, electeur):
    if candidat not in elections:
        print("Candidat introuvable :", candidat)
        return

    nouvelle_liste = [pair for pair in elections[candidat] if pair[0] != electeur]
    if len(nouvelle_liste) == len(elections[candidat]):
        print("Aucun vote trouvé pour", electeur, "chez", candidat)
    else:
        elections[candidat] = nouvelle_liste
        print("Vote annulé pour", electeur, "chez", candidat)


def AjouterVote(elections, candidat, electeur, nb_votes):
    if candidat not in elections:
        elections[candidat] = []
    elections[candidat].append((electeur, nb_votes))
    print("Vote ajouté :", electeur, "->", candidat, "(", nb_votes, "votes )")


def main():
    elections = {}

    # 1. Création depuis le clavier
    CreationElections(elections)

    # 2. Affichage des résultats
    print("\n--- Résultats ---")
    AfficherResultats(elections)

    # 3. Candidat(s) avec le plus de votes
    print("\n--- Meilleur(s) candidat(s) ---")
    print("Candidat(s) avec le plus de votes :", CandidatMaxVotes(elections))

    # 4. Électeurs distincts
    print("\n--- Électeurs distincts ---")
    print("Électeurs distincts ayant voté :", ElecteursDistincts(elections))

    # 5. Test AnnulerVote
    print("\n--- Test AnnulerVote ---")
    AnnulerVote(elections, "Candidat A", "Electeur 2")
    AnnulerVote(elections, "Candidat A", "Electeur 99")

    # 6. Test AjouterVote
    print("\n--- Test AjouterVote ---")
    AjouterVote(elections, "Candidat B", "Electeur 1", 3)
    AjouterVote(elections, "Candidat C", "Electeur 7", 5)

    # Résultats mis à jour
    print("\n--- Résultats finaux ---")
    AfficherResultats(elections)
    print("Candidat(s) avec le plus de votes :", CandidatMaxVotes(elections))
    print("Électeurs distincts ayant voté :", ElecteursDistincts(elections))

main()