"""Classe Adherent."""

from itertools import count

from .erreurs import TropDEmprunts

MAX_EMPRUNTS = 3


class Adherent:
    """Un adhérent de la médiathèque et la liste de ses emprunts en cours."""

    _compteur = count(1)

    def __init__(self, nom):
        self.nom = nom
        self.numero = f"A{next(Adherent._compteur):03d}"
        self._emprunts = []

    @property
    def emprunts(self):
        """Copie de la liste des documents actuellement empruntés."""
        return list(self._emprunts)

    def emprunter_document(self, document):
        if len(self._emprunts) >= MAX_EMPRUNTS:
            raise TropDEmprunts(
                f"{self.nom} a déjà {MAX_EMPRUNTS} emprunts en cours."
            )
        self._emprunts.append(document)

    def rendre_document(self, document):
        if document in self._emprunts:
            self._emprunts.remove(document)

    def __len__(self):
        return len(self._emprunts)

    def __str__(self):
        return f"{self.nom} ({self.numero})"
