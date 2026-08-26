"""Classe Mediatheque : orchestre documents, adhérents et prêts."""

from .adherent import Adherent
from .erreurs import DocumentIndisponible, DocumentInconnu


class Pret:
    """Confirmation d'un emprunt, retournée par Mediatheque.emprunter()."""

    def __init__(self, document):
        self.document = document

    def __str__(self):
        return f"{self.document} - à rendre sous {self.document.duree_pret()} jours"


class Mediatheque:
    """Gère les documents, les adhérents, et les règles de prêt."""

    def __init__(self, nom):
        self.nom = nom
        self._documents = {}
        self._adherents = {}

    def ajouter_document(self, document):
        self._documents[document.code] = document

    def inscrire(self, nom):
        adherent = Adherent(nom)
        self._adherents[adherent.numero] = adherent
        return adherent

    def _get_document(self, code):
        try:
            return self._documents[code]
        except KeyError:
            raise DocumentInconnu(f"Aucun document avec le code {code!r}.") from None

    def _get_adherent(self, numero):
        try:
            return self._adherents[numero]
        except KeyError:
            raise DocumentInconnu(f"Aucun adhérent avec le numéro {numero!r}.") from None

    def emprunter(self, numero, code):
        adherent = self._get_adherent(numero)
        document = self._get_document(code)

        if not document.disponible:
            raise DocumentIndisponible(f'"{document.titre}" est déjà emprunté.')

        # Si le quota est dépassé, TropDEmprunts est levée ici et
        # aucun état n'a encore été modifié : pas d'effet de bord.
        adherent.emprunter_document(document)
        document._marquer_emprunte()
        return Pret(document)

    def rendre(self, numero, code):
        adherent = self._get_adherent(numero)
        document = self._get_document(code)

        document._marquer_rendu()
        adherent.rendre_document(document)

    def rechercher(self, mot):
        """Tous les documents dont le titre contient `mot` (insensible à la casse)."""
        mot = mot.lower()
        return [doc for doc in self._documents.values() if mot in doc.titre.lower()]

    def documents_disponibles(self):
        return [doc for doc in self._documents.values() if doc.disponible]

    def emprunts_de(self, numero):
        return self._get_adherent(numero).emprunts
