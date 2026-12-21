from decimal import Decimal

import pytest

from soukconnect.cooperative import Cooperative
from soukconnect.produit import Produit


def test_publication_par_une_autre_cooperative():
    cooperative_proprietaire = Cooperative("Coopérative A", "Essaouira")
    autre_cooperative = Cooperative("Coopérative B", "Marrakech")

    produit = Produit(
        "ARG-250",
        "Produit exemple",
        Decimal("149.90"),
        20,
        cooperative_proprietaire,
    )

    with pytest.raises(ValueError):
        autre_cooperative.publier(produit)

    assert produit not in autre_cooperative.produits
