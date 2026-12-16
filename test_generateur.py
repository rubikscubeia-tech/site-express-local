from generateur import generer_page


def test_page_contient_les_informations():
    page = generer_page("Boulangerie Soleil", "Pain au levain",
                        "7h-19h", "12 rue des Lilas",
                        ["Pain", "Viennoiseries"])
    for texte in ["Boulangerie Soleil", "Pain au levain", "7h-19h",
                  "12 rue des Lilas", "Viennoiseries"]:
        assert texte in page


def test_aucun_code_injecte_ne_passe():
    page = generer_page("<script>alert(1)</script>", "Test", "", "",
                        ["<img src=x onerror=alert(2)>"])
    assert "<script>alert(1)</script>" not in page
    assert "onerror=alert(2)>" not in page.replace("&lt;", "<") or \
        "&lt;img" in page


def test_nom_obligatoire():
    try:
        generer_page("", "Test", "", "", [])
    except ValueError:
        return
    raise AssertionError("un nom vide a été accepté")


def test_bouton_appeler():
    page = generer_page("Atelier Vélo", "Réparation", "9h-18h", "3 rue Verte",
                        ["Crevaison"], telephone="06 12 34 56 78")
    assert 'href="tel:0612345678"' in page
    page_sans = generer_page("Atelier Vélo", "Réparation", "", "", [])
    assert "tel:" not in page_sans


if __name__ == "__main__":
    test_page_contient_les_informations()
    test_aucun_code_injecte_ne_passe()
    test_nom_obligatoire()
    test_bouton_appeler()
    print("Tous les tests passent (4/4).")
