from dataclasses import dataclass
from decimal import Decimal

from soukconnect.outils import arrondir, formater_prix


@dataclass(frozen=True)
class Montant:
    valeur: Decimal

    def __init__(self, valeur: str | Decimal):
        object.__setattr__(self, "valeur", arrondir(Decimal(valeur)))

    def __add__(self, autre: "Montant") -> "Montant":
        return Montant(self.valeur + autre.valeur)

    def __mul__(self, quantite: int) -> "Montant":
        return Montant(self.valeur * quantite)

    def __str__(self) -> str:
        return formater_prix(self.valeur)
