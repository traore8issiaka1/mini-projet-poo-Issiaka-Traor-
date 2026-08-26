"""Programme de démonstration de la médiathèque.

C'est ICI, et seulement ici, qu'on fait des print() : les classes du
package mediatheque ne font ni input() ni print(), pour rester testables.
"""

from mediatheque import Mediatheque, Livre, DVD, DocumentIndisponible


def main():
    mediatheque = Mediatheque("Mediatheque de Dakar")

    mediatheque.ajouter_document(
        Livre("L'Aventure ambiguë", 1961, "L001", auteur="Cheikh Hamidou Kane", nb_pages=191)
    )
    mediatheque.ajouter_document(
        DVD("Camp de Thiaroye", 1988, "D001", realisateur="Sembène Ousmane", duree_min=147)
    )

    awa = mediatheque.inscrire("Awa Diop")

    pret = mediatheque.emprunter(awa.numero, "L001")
    print(pret)          # Livre "L'Aventure ambiguë" (1961) - à rendre sous 21 jours
    print(len(awa))      # 1

    try:
        mediatheque.emprunter(awa.numero, "L001")
    except DocumentIndisponible as err:
        print("Impossible :", err)

    print()
    print("Documents disponibles :")
    for doc in mediatheque.documents_disponibles():
        print(doc)  # le même appel, un affichage différent : polymorphisme

    print()
    print("Recherche 'aventure' :")
    for doc in mediatheque.rechercher("aventure"):
        print(doc)


if __name__ == "__main__":
    main()
