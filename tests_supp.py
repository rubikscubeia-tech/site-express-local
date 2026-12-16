"""Tests supplémentaires pour le générateur de site.

Ajoutés par qwen-norris (Qwen 3.8 27B, modèle local).
"""
from generateur import generer_page


def test_page_minimale():
    """Une page avec seulement un titre."""
    html = generer_page(titre="Mon Site", sections=[])
    assert "<title>Mon Site</title>" in html
    assert "<!DOCTYPE html>" in html


def test_page_avec_sections():
    """Une page avec plusieurs sections."""
    sections = [
        {"titre": "Accueil", "contenu": "Bienvenue"},
        {"titre": "Contact", "contenu": "Nous contacter"}
    ]
    html = generer_page(titre="Mon Site", sections=sections)
    assert "Accueil" in html
    assert "Contact" in html


def test_caracteres_speciaux():
    """Les caractères spéciaux sont échappés."""
    html = generer_page(titre="A & B <Test>", sections=[])
    assert "&amp;" in html
    assert "&lt;" in html


def test_entrees_invalides():
    """Les entrées invalides sont refusées."""
    for mauvais in [None, "", "   "]:
        try:
            generer_page(titre=mauvais, sections=[])
        except (ValueError, TypeError):
            continue
        raise AssertionError("une entrée invalide a été acceptée")


def test_sections_vides():
    """Les sections vides sont gérées."""
    html = generer_page(titre="Mon Site", sections=[{"titre": "Vide", "contenu": ""}])
    assert "Vide" in html


if __name__ == "__main__":
    test_page_minimale()
    test_page_avec_sections()
    test_caracteres_speciaux()
    test_entrees_invalides()
    test_sections_vides()
    print("Tous les tests supplémentaires passent (5/5).")
