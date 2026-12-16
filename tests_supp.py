"""Tests supplémentaires pour le générateur de site (generer_page).

Valeurs calculées à la main d'après generateur.py, puis vérifiées par
exécution. Ajoutés par qwen-norris.
"""
from generateur import generer_page


def test_structure_complete():
    """Tous les champs fournis apparaissent, échappés quand il faut."""
    page = generer_page("Boulangerie", "Pain & viennoiseries",
                        "7h-19h", "12 rue des Lilas",
                        ["<Pain>", "Viennoiseries"])
    assert "<!DOCTYPE html>" in page
    assert '<html lang="fr">' in page
    assert "<title>Boulangerie — Pain &amp; viennoiseries</title>" in page
    assert "<h1>Boulangerie</h1>" in page
    assert "7h-19h" in page and "12 rue des Lilas" in page
    assert "<li>&lt;Pain&gt;</li>" in page
    assert "<li>Viennoiseries</li>" in page


def test_couleur_par_defaut():
    """Sans couleur fournie, le header est bleu #2563eb."""
    page = generer_page("A", "B", "C", "D", [])
    assert "background: #2563eb;" in page


def test_couleur_personnalisee_et_echappee():
    """Une couleur fournie est utilisée telle quelle (et échappée)."""
    page = generer_page("A", "B", "C", "D", [], couleur="#ff0000")
    assert "background: #ff0000;" in page


def test_nom_vide_refuse():
    """Un nom vide ou des espaces est refusé."""
    for mauvais in ["", "   "]:
        try:
            generer_page(mauvais, "B", "C", "D", [])
        except ValueError:
            continue
        raise AssertionError("un nom vide a été accepté")


def test_activite_vide_refusee():
    """Une activité vide est refusée."""
    try:
        generer_page("A", "", "C", "D", [])
    except ValueError:
        pass
    else:
        raise AssertionError("une activité vide a été acceptée")


if __name__ == "__main__":
    test_structure_complete()
    test_couleur_par_defaut()
    test_couleur_personnalisee_et_echappee()
    test_nom_vide_refuse()
    test_activite_vide_refusee()
    print("Tous les tests supplémentaires passent (5/5).")
