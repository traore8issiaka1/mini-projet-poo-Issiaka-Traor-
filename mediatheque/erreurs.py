class MediathequeError(Exception):
    """Classe de base pour toutes les erreurs de la médiathèque."""


class DocumentIndisponible(MediathequeError):
    """Levée quand on tente d'emprunter un document déjà prêté."""


class TropDEmprunts(MediathequeError):
    """Levée quand un adhérent dépasse son quota d'emprunts (3 max)."""


class DocumentInconnu(MediathequeError):
    """Levée quand on référence un code de document (ou un numéro
    d'adhérent) qui n'existe pas dans la médiathèque."""
