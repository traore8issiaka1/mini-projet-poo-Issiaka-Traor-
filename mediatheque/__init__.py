"""Package mediatheque : gestion d'une petite médiathèque."""

from .documents import Document, Livre, DVD
from .adherent import Adherent
from .mediatheque import Mediatheque, Pret
from .erreurs import (
    MediathequeError,
    DocumentIndisponible,
    TropDEmprunts,
    DocumentInconnu,
)

__all__ = [
    "Document",
    "Livre",
    "DVD",
    "Adherent",
    "Mediatheque",
    "Pret",
    "MediathequeError",
    "DocumentIndisponible",
    "TropDEmprunts",
    "DocumentInconnu",
]
