import random
import sys


def deck_erstellen(
    anzahl_farben: int, anzahl_werte: int
) -> tuple[tuple[int, int], ...]:
    # Jede Karte ist ein Tupel (wert, farbe). Das Deck ist ein Tupel dieser Karten.
    if anzahl_farben < 1 or anzahl_werte < 1:
        raise ValueError("Farben und Werte müssen mindestens 1 sein.")
    karten = []
    for farbe in range(anzahl_farben):
        for wert in range(anzahl_werte):
            karten.append((wert, farbe))
    return tuple(karten)


def karten_ziehen(
    deck: tuple[tuple[int, int], ...], handgroesse: int
) -> tuple[tuple[int, int], ...]:
    # Die Hand ist ein Tupel aus Karten. Das Deck bleibt unverändert.
    if handgroesse < 1:
        raise ValueError("Die Handgröße muss mindestens 1 sein.")
    if handgroesse > len(deck):
        raise ValueError("Die Handgröße darf nicht größer als die Deckgröße sein.")
    return tuple(random.sample(deck, handgroesse))


def karten_werte(hand: tuple[tuple[int, int], ...]) -> list[int]:
    werte = []
    for wert, _farbe in hand:
        werte.append(wert)
    return werte


def karten_farben(hand: tuple[tuple[int, int], ...]) -> list[int]:
    farben = []
    for _wert, farbe in hand:
        farben.append(farbe)
    return farben


def haeufigkeiten(hand: tuple[tuple[int, int], ...]) -> list[int]:
    zaehlung: dict[int, int] = {}
    for wert in karten_werte(hand):
        if wert in zaehlung:
            zaehlung[wert] = zaehlung[wert] + 1
        else:
            zaehlung[wert] = 1
    return list(zaehlung.values())


def ist_paar(hand: tuple[tuple[int, int], ...], paargroesse: int) -> bool:
    return paargroesse in haeufigkeiten(hand)


def ist_zwei_paar(
    hand: tuple[tuple[int, int], ...], paargroesse: int, anzahl_paare: int
) -> bool:
    return haeufigkeiten(hand).count(paargroesse) == anzahl_paare


def ist_drilling(
    hand: tuple[tuple[int, int], ...], drillinggroesse: int
) -> bool:
    return drillinggroesse in haeufigkeiten(hand)


def ist_vierling(
    hand: tuple[tuple[int, int], ...], vierlinggroesse: int
) -> bool:
    return vierlinggroesse in haeufigkeiten(hand)


def ist_full_house(
    hand: tuple[tuple[int, int], ...], paargroesse: int, drillinggroesse: int
) -> bool:
    werte = haeufigkeiten(hand)
    return paargroesse in werte and drillinggroesse in werte


def ist_flush(hand: tuple[tuple[int, int], ...]) -> bool:
    farben = karten_farben(hand)
    if not farben:
        return False
    erste = farben[0]
    for farbe in farben:
        if farbe != erste:
            return False
    return True


def ist_strasse(
    hand: tuple[tuple[int, int], ...], anzahl_werte: int, handgroesse: int
) -> bool:
    werte = sorted(set(karten_werte(hand)))
    if len(werte) != handgroesse:
        return False

    anfang = werte[0]
    if werte == list(range(anfang, anfang + handgroesse)):
        return True

    # Ass als niedrigste Karte: A, 2, 3, 4, 5
    ass = anzahl_werte - 1
    rad = list(range(handgroesse - 1))
    rad.append(ass)
    return werte == sorted(rad)


def ist_straight_flush(
    hand: tuple[tuple[int, int], ...], anzahl_werte: int, handgroesse: int
) -> bool:
    return ist_flush(hand) and ist_strasse(hand, anzahl_werte, handgroesse)


def ist_royal(
    hand: tuple[tuple[int, int], ...], anzahl_werte: int, handgroesse: int
) -> bool:
    if not ist_straight_flush(hand, anzahl_werte, handgroesse):
        return False
    oberste = set(range(anzahl_werte - handgroesse, anzahl_werte))
    return set(karten_werte(hand)) == oberste


def alle_kombinationen() -> list[str]:
    return [
        "Royal Flush",
        "Straight Flush",
        "Vierling",
        "Full House",
        "Flush",
        "Straße",
        "Drilling",
        "Zwei Paare",
        "Paar",
        "Höchste Karte",
    ]


def beste_kombination(
    hand: tuple[tuple[int, int], ...],
    anzahl_werte: int,
    handgroesse: int,
    paargroesse: int,
    anzahl_paare: int,
    drillinggroesse: int,
    vierlinggroesse: int,
) -> str:
    if ist_royal(hand, anzahl_werte, handgroesse):
        return "Royal Flush"
    if ist_straight_flush(hand, anzahl_werte, handgroesse):
        return "Straight Flush"
    if ist_vierling(hand, vierlinggroesse):
        return "Vierling"
    if ist_full_house(hand, paargroesse, drillinggroesse):
        return "Full House"
    if ist_flush(hand):
        return "Flush"
    if ist_strasse(hand, anzahl_werte, handgroesse):
        return "Straße"
    if ist_drilling(hand, drillinggroesse):
        return "Drilling"
    if ist_zwei_paar(hand, paargroesse, anzahl_paare):
        return "Zwei Paare"
    if ist_paar(hand, paargroesse):
        return "Paar"
    return "Höchste Karte"


def karte_anzeigen(
    karte: tuple[int, int], wert_namen: list[str], farben: list[str]
) -> str:
    wert, farbe = karte
    return f"{wert_namen[wert]} {farben[farbe]}"


def hand_anzeigen(
    hand: tuple[tuple[int, int], ...], wert_namen: list[str], farben: list[str]
) -> None:
    print("Deine Karten:")
    for karte in hand:
        print(karte_anzeigen(karte, wert_namen, farben))


def anteil_prozent(anzahl: int, gesamt: int, prozent_basis: int) -> float:
    if gesamt == 0:
        raise ValueError("Die Gesamtanzahl muss größer als 0 sein.")
    return anzahl / gesamt * prozent_basis


def simuliere(
    runden: int,
    deck: tuple[tuple[int, int], ...],
    handgroesse: int,
    anzahl_werte: int,
    paargroesse: int,
    anzahl_paare: int,
    drillinggroesse: int,
    vierlinggroesse: int,
) -> dict[str, int]:
    zaehler: dict[str, int] = {}
    for name in alle_kombinationen():
        zaehler[name] = 0

    for _ in range(runden):
        hand = karten_ziehen(deck, handgroesse)
        name = beste_kombination(
            hand,
            anzahl_werte,
            handgroesse,
            paargroesse,
            anzahl_paare,
            drillinggroesse,
            vierlinggroesse,
        )
        zaehler[name] = zaehler[name] + 1
    return zaehler


def vergleichstabelle(
    ergebnis: dict[str, int],
    runden: int,
    literatur_anzahl: dict[str, int],
    literatur_gesamt: int,
    prozent_basis: int,
    nachkommastellen: int,
) -> None:
    kopf = (
        f"{'Kombination':<16}"
        f"{'Anzahl':>10}"
        f"{'Meine %':>12}"
        f"{'Real %':>12}"
        f"{'Differenz':>12}"
    )
    print(kopf)
    print("-" * len(kopf))
    for name in alle_kombinationen():
        anzahl = ergebnis[name]
        tatsaechlich = anteil_prozent(anzahl, runden, prozent_basis)
        real = anteil_prozent(literatur_anzahl[name], literatur_gesamt, prozent_basis)
        tatsaechlich_text = f"{tatsaechlich:.{nachkommastellen}f}"
        real_text = f"{real:.{nachkommastellen}f}"
        differenz = float(tatsaechlich_text) - float(real_text)
        differenz_text = f"{differenz:+.{nachkommastellen}f}"
        print(
            f"{name:<16}"
            f"{anzahl:>10}"
            f"{tatsaechlich_text:>12}"
            f"{real_text:>12}"
            f"{differenz_text:>12}"
        )


def main() -> None:
    # Spielregeln nur hier. Die Funktionen bekommen sie als Parameter.
    anzahl_farben = 4
    anzahl_werte = 13
    deckgroesse = anzahl_farben * anzahl_werte
    handgroesse = 5
    paargroesse = 2
    anzahl_paare = 2
    drillinggroesse = 3
    vierlinggroesse = 4
    prozent_basis = 100
    nachkommastellen = 2
    standard_runden = 100000

    wert_namen = [
        "2", "3", "4", "5", "6", "7", "8", "9", "10",
        "Bube", "Dame", "König", "Ass",
    ]
    farben = ["Kreuz", "Pik", "Herz", "Karo"]

    # Anzahl der 5er-Hände bei 52 Karten, C(52, 5) = 2_598_960.
    # Quelle: Poker probability (z. B. Wikipedia).
    literatur_deck = 52
    literatur_hand = 5
    literatur_gesamt = 2598960
    literatur_anzahl = {
        "Royal Flush": 4,
        "Straight Flush": 36,
        "Vierling": 624,
        "Full House": 3744,
        "Flush": 5108,
        "Straße": 10200,
        "Drilling": 54912,
        "Zwei Paare": 123552,
        "Paar": 1098240,
        "Höchste Karte": 1302540,
    }

    try:
        if len(wert_namen) != anzahl_werte:
            raise ValueError("Es braucht genau einen Namen pro Kartenwert.")
        if len(farben) != anzahl_farben:
            raise ValueError("Es braucht genau einen Namen pro Farbe.")
        if sum(literatur_anzahl.values()) != literatur_gesamt:
            raise ValueError("Die Literaturwerte ergeben nicht die Gesamtanzahl.")
        for name in alle_kombinationen():
            if name not in literatur_anzahl:
                raise ValueError(f"Kein Literaturwert für {name}.")

        deck = deck_erstellen(anzahl_farben, anzahl_werte)
        if len(deck) != deckgroesse:
            raise ValueError("Die Deckgröße passt nicht zu Farben und Werten.")

        eingabe = input(f"Anzahl der Spiele [{standard_runden}]: ").strip()
        if eingabe == "":
            runden = standard_runden
        else:
            try:
                runden = int(eingabe)
            except ValueError:
                raise ValueError("Bitte eine ganze Zahl eingeben.") from None
        if runden < 1:
            raise ValueError("Die Anzahl der Spiele muss mindestens 1 sein.")

        beispiel = karten_ziehen(deck, handgroesse)
        hand_anzeigen(beispiel, wert_namen, farben)

        # Ternärer Operator über ein Dictionary: True/False wird zu einem Text.
        ja_nein = {True: "ja", False: "nein"}
        checks = [
            ("Paar", ist_paar(beispiel, paargroesse)),
            ("Zwei Paare", ist_zwei_paar(beispiel, paargroesse, anzahl_paare)),
            ("Drilling", ist_drilling(beispiel, drillinggroesse)),
            ("Vierling", ist_vierling(beispiel, vierlinggroesse)),
            ("Full House", ist_full_house(beispiel, paargroesse, drillinggroesse)),
            ("Flush", ist_flush(beispiel)),
            ("Straße", ist_strasse(beispiel, anzahl_werte, handgroesse)),
            ("Straight Flush", ist_straight_flush(beispiel, anzahl_werte, handgroesse)),
            ("Royal Flush", ist_royal(beispiel, anzahl_werte, handgroesse)),
        ]
        print("Einzelchecks, die sich überlappen können:")
        for name, trifft_zu in checks:
            print(f"{name}: {ja_nein[trifft_zu]}")

        beste = beste_kombination(
            beispiel,
            anzahl_werte,
            handgroesse,
            paargroesse,
            anzahl_paare,
            drillinggroesse,
            vierlinggroesse,
        )
        print(f"Beste Kombination: {beste}")

        ergebnis = simuliere(
            runden,
            deck,
            handgroesse,
            anzahl_werte,
            paargroesse,
            anzahl_paare,
            drillinggroesse,
            vierlinggroesse,
        )

        print()
        print(f"Ergebnis nach {runden} Spielen, Deck {len(deck)}, Hand {handgroesse}")
        print("Gezählt wird die beste Kombination jeder Hand.")
        if len(deck) == literatur_deck and handgroesse == literatur_hand:
            print("Differenz = tatsächlich - real, in Prozentpunkten")
            vergleichstabelle(
                ergebnis,
                runden,
                literatur_anzahl,
                literatur_gesamt,
                prozent_basis,
                nachkommastellen,
            )
        else:
            print("Für diese Deck- oder Handgröße gibt es keine Literaturwerte.")
            for name in alle_kombinationen():
                prozent = anteil_prozent(ergebnis[name], runden, prozent_basis)
                prozent_text = f"{prozent:.{nachkommastellen}f}"
                print(f"{name:<16}{ergebnis[name]:>8}{prozent_text:>11} %")
    except ValueError as fehler:
        print(f"Eingabe ungültig: {fehler}")
        sys.exit(1)
    except Exception as fehler:
        print(f"Unerwarteter Fehler: {fehler}")
        sys.exit(1)


if __name__ == "__main__":
    main()
