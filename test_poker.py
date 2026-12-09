import pytest

import poker

ANZAHL_FARBEN = 4
ANZAHL_WERTE = 13
HANDGROESSE = 5
PAARGROESSE = 2
ANZAHL_PAARE = 2
DRILLINGGROESSE = 3
VIERLINGGROESSE = 4
PROZENT_BASIS = 100

WERT_NAMEN = [
    "2", "3", "4", "5", "6", "7", "8", "9", "10",
    "Bube", "Dame", "König", "Ass",
]
FARBEN = ["Kreuz", "Pik", "Herz", "Karo"]


def karte(farbe: int, wert: int) -> tuple[int, int]:
    return (wert, farbe)


def hand_aus(*karten: tuple[int, int]) -> tuple[tuple[int, int], ...]:
    return tuple(karten)


def beste(hand: tuple[tuple[int, int], ...]) -> str:
    return poker.beste_kombination(
        hand,
        ANZAHL_WERTE,
        HANDGROESSE,
        PAARGROESSE,
        ANZAHL_PAARE,
        DRILLINGGROESSE,
        VIERLINGGROESSE,
    )


def test_deck_und_hand_sind_tupel() -> None:
    deck = poker.deck_erstellen(ANZAHL_FARBEN, ANZAHL_WERTE)
    assert isinstance(deck, tuple)
    assert len(deck) == ANZAHL_FARBEN * ANZAHL_WERTE
    assert deck[0] == (0, 0)
    assert deck[-1] == (ANZAHL_WERTE - 1, ANZAHL_FARBEN - 1)

    hand = poker.karten_ziehen(deck, HANDGROESSE)
    assert isinstance(hand, tuple)
    assert len(hand) == HANDGROESSE
    assert len(set(hand)) == HANDGROESSE
    for karte_in_hand in hand:
        assert karte_in_hand in deck

    with pytest.raises(ValueError):
        poker.karten_ziehen(deck, len(deck) + 1)


def test_ist_paar() -> None:
    gespielt = hand_aus(
        karte(0, 12), karte(1, 12), karte(0, 0), karte(1, 1), karte(2, 3)
    )
    assert poker.ist_paar(gespielt, PAARGROESSE)
    assert not poker.ist_drilling(gespielt, DRILLINGGROESSE)
    assert beste(gespielt) == "Paar"


def test_zwei_paar() -> None:
    gespielt = hand_aus(
        karte(0, 12), karte(1, 12), karte(0, 11), karte(1, 11), karte(2, 0)
    )
    assert poker.ist_zwei_paar(gespielt, PAARGROESSE, ANZAHL_PAARE)
    assert beste(gespielt) == "Zwei Paare"


def test_drilling_und_vierling() -> None:
    drilling = hand_aus(
        karte(0, 12), karte(1, 12), karte(2, 12), karte(0, 0), karte(1, 3)
    )
    assert poker.ist_drilling(drilling, DRILLINGGROESSE)
    assert beste(drilling) == "Drilling"

    vierling = hand_aus(
        karte(0, 12), karte(1, 12), karte(2, 12), karte(3, 12), karte(0, 0)
    )
    assert poker.ist_vierling(vierling, VIERLINGGROESSE)
    assert beste(vierling) == "Vierling"


def test_full_house_ist_nicht_nur_drilling() -> None:
    gespielt = hand_aus(
        karte(0, 12), karte(1, 12), karte(2, 12), karte(0, 11), karte(1, 11)
    )
    assert poker.ist_full_house(gespielt, PAARGROESSE, DRILLINGGROESSE)
    assert poker.ist_paar(gespielt, PAARGROESSE)
    assert beste(gespielt) == "Full House"


def test_flush_und_strasse() -> None:
    flush = hand_aus(karte(2, 0), karte(2, 1), karte(2, 2), karte(2, 3), karte(2, 5))
    assert poker.ist_flush(flush)
    assert not poker.ist_strasse(flush, ANZAHL_WERTE, HANDGROESSE)
    assert beste(flush) == "Flush"

    strasse = hand_aus(karte(0, 0), karte(1, 1), karte(2, 2), karte(3, 3), karte(0, 4))
    assert poker.ist_strasse(strasse, ANZAHL_WERTE, HANDGROESSE)
    assert not poker.ist_flush(strasse)
    assert beste(strasse) == "Straße"


def test_strasse_mit_ass_unten() -> None:
    rad = hand_aus(karte(0, 12), karte(1, 0), karte(2, 1), karte(3, 2), karte(0, 3))
    assert poker.ist_strasse(rad, ANZAHL_WERTE, HANDGROESSE)
    assert beste(rad) == "Straße"


def test_rad_in_einer_farbe_ist_straight_flush() -> None:
    rad_flush = hand_aus(
        karte(0, 12), karte(0, 0), karte(0, 1), karte(0, 2), karte(0, 3)
    )
    assert poker.ist_straight_flush(rad_flush, ANZAHL_WERTE, HANDGROESSE)
    assert not poker.ist_royal(rad_flush, ANZAHL_WERTE, HANDGROESSE)
    assert beste(rad_flush) == "Straight Flush"


def test_straight_flush_und_royal() -> None:
    straight_flush = hand_aus(
        karte(1, 0), karte(1, 1), karte(1, 2), karte(1, 3), karte(1, 4)
    )
    assert poker.ist_straight_flush(straight_flush, ANZAHL_WERTE, HANDGROESSE)
    assert not poker.ist_royal(straight_flush, ANZAHL_WERTE, HANDGROESSE)
    assert beste(straight_flush) == "Straight Flush"

    royal = hand_aus(karte(0, 8), karte(0, 9), karte(0, 10), karte(0, 11), karte(0, 12))
    assert poker.ist_royal(royal, ANZAHL_WERTE, HANDGROESSE)
    assert beste(royal) == "Royal Flush"


def test_hoechste_karte() -> None:
    gespielt = hand_aus(karte(0, 0), karte(1, 1), karte(2, 2), karte(3, 3), karte(0, 5))
    assert beste(gespielt) == "Höchste Karte"


def test_handgroesse_ist_parameter() -> None:
    drei_in_folge = hand_aus(karte(0, 0), karte(1, 1), karte(2, 2))
    assert poker.ist_strasse(drei_in_folge, ANZAHL_WERTE, 3)
    assert not poker.ist_strasse(drei_in_folge, ANZAHL_WERTE, HANDGROESSE)


def test_karte_anzeigen() -> None:
    assert poker.karte_anzeigen((0, 0), WERT_NAMEN, FARBEN) == "2 Kreuz"
    assert poker.karte_anzeigen((12, 3), WERT_NAMEN, FARBEN) == "Ass Karo"


def test_anteil_prozent() -> None:
    assert poker.anteil_prozent(1, 4, PROZENT_BASIS) == 25
    assert f"{poker.anteil_prozent(1, 3, PROZENT_BASIS):.2f}" == "33.33"
    with pytest.raises(ValueError):
        poker.anteil_prozent(1, 0, PROZENT_BASIS)


def test_simulation_zaehlt_jede_runde_genau_einmal() -> None:
    deck = poker.deck_erstellen(ANZAHL_FARBEN, ANZAHL_WERTE)
    leer = poker.simuliere(
        0, deck, HANDGROESSE, ANZAHL_WERTE,
        PAARGROESSE, ANZAHL_PAARE, DRILLINGGROESSE, VIERLINGGROESSE,
    )
    assert sum(leer.values()) == 0

    ergebnis = poker.simuliere(
        40, deck, HANDGROESSE, ANZAHL_WERTE,
        PAARGROESSE, ANZAHL_PAARE, DRILLINGGROESSE, VIERLINGGROESSE,
    )
    assert sum(ergebnis.values()) == 40
    assert set(ergebnis) == set(poker.alle_kombinationen())
