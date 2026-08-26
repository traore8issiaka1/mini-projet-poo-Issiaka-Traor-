from abc import ABC, abstractmethod

class Document(ABC):
    """Classe de base abstraite pour tout document prêtable."""

    def __init__(self, titre, annee, code):
        self._titre = titre
        self._annee = annee
        self._code = code
        self._disponible = True

    # --- Encapsulation : lecture seule depuis l'extérieur -----------
    @property
    def titre(self):
        return self._titre

    @property
    def annee(self):
        return self._annee

    @property
    def code(self):
        return self._code

    @property
    def disponible(self):
        return self._disponible

    # --- Réservé à la Mediatheque (même package) ---------------------
    def _marquer_emprunte(self):
        self._disponible = False

    def _marquer_rendu(self):
        self._disponible = True

    # --- Abstraction : chaque sous-classe doit répondre -------------
    @abstractmethod
    def duree_pret(self):
        """Nombre de jours de prêt autorisé pour ce type de document."""
        raise NotImplementedError

    # --- Méthodes spéciales -------------------------------------------
    def __eq__(self, other):
        if not isinstance(other, Document):
            return NotImplemented
        return self._code == other.code

    def __hash__(self):
        return hash(self._code)

    def __str__(self):
        return f'{self.__class__.__name__} "{self._titre}" ({self._annee})'


class Livre(Document):
    """Un livre : se prête pour 21 jours."""

    DUREE_PRET = 21

    def __init__(self, titre, annee, code, auteur, nb_pages):
        super().__init__(titre, annee, code)
        self.auteur = auteur
        self.nb_pages = nb_pages

    def duree_pret(self):
        return self.DUREE_PRET

    def __str__(self):
        return f"{super().__str__()} - {self.auteur}, {self.nb_pages} pages"


class DVD(Document):
    """Un DVD : se prête pour 7 jours."""

    DUREE_PRET = 7

    def __init__(self, titre, annee, code, realisateur, duree_min):
        super().__init__(titre, annee, code)
        self.realisateur = realisateur
        self.duree_min = duree_min

    def duree_pret(self):
        return self.DUREE_PRET

    def __str__(self):
        return f"{super().__str__()} - réalisé par {self.realisateur}, {self.duree_min} min"
