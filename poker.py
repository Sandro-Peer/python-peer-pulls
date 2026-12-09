import random
import sys


def karten_ziehen(deckgroesse: int, handgroesse: int) -> list[int]:
    if deckgroesse < 1 or handgroesse < 1:
        raise ValueError("Deckgröße und Handgröße müssen mindestens 1 sein.")
    if handgroesse > deckgroesse:
        raise ValueError("Die Handgröße darf nicht größer als die Deckgröße sein.")
    return random.sample(range(deckgroesse), handgroesse)


def karten_werte(hand: list[int], anzahl_werte: int) -> list[int]:
    werte = []
    for karte in hand:
        werte.append(karte % anzahl_werte)
    return werte


def karten_farben(hand: list[int], anzahl_werte: int) -> list[int]:
    farben = []
    for karte in hand:
        farben.append(karte // anzahl_werte)
    return farben


def haeufigkeiten(hand: list[int], anzahl_werte: int) -> list[int]:
    zaehlung: dict[int, int] = {}
    for wert in karten_werte(hand, anzahl_werte):
        if wert in zaehlung:
            zaehlung[wert] = zaehlung[wert] + 1
        else:
            zaehlung[wert] = 1
    return list(zaehlung.values())


def ist_paar(hand: list[int], anzahl_werte: int, paargroesse: int) -> bool:
    return paargroesse in haeufigkeiten(hand, anzahl_werte)


def ist_zwei_paar(
    hand: list[int],
    anzahl_werte: int,
    paargroesse: int,
    anzahl_paare: int,
) -> bool:
    return haeufigkeiten(hand, anzahl_werte).count(paargroesse) == anzahl_paare


def ist_drilling(hand: list[int], anzahl_werte: int, drillinggroesse: int) -> bool:
    return drillinggroesse in haeufigkeiten(hand, anzahl_werte)


def ist_vierling(hand: list[int], anzahl_werte: int, vierlinggroesse: int) -> bool:
    return vierlinggroesse in haeufigkeiten(hand, anzahl_werte)


def ist_full_house(
    hand: list[int],
    anzahl_werte: int,
    paargroesse: int,
    drillinggroesse: int,
) -> bool:
    werte = haeufigkeiten(hand, anzahl_werte)
    return paargroesse in werte and drillinggroesse in werte


def ist_flush(hand: list[int], anzahl_werte: int) -> bool:
    farben = karten_farben(hand, anzahl_werte)
    if not farben:
        return False
    erste = farben[0]
    for farbe in farben:
        if farbe != erste:
            return False
    return True


def ist_strasse(hand: list[int], anzahl_werte: int, handgroesse: int) -> bool:
    werte = sorted(set(karten_werte(hand, anzahl_werte)))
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
    hand: list[int], anzahl_werte: int, handgroesse: int
) -> bool:
    return ist_flush(hand, anzahl_werte) and ist_strasse(hand, anzahl_werte, handgroesse)


def ist_royal(hand: list[int], anzahl_werte: int, handgroesse: int) -> bool:
    if not ist_straight_flush(hand, anzahl_werte, handgroesse):
        return False
    oberste = set(range(anzahl_werte - handgroesse, anzahl_werte))
    return set(karten_werte(hand, anzahl_werte)) == oberste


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
    hand: list[int],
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
    if ist_vierling(hand, anzahl_werte, vierlinggroesse):
        return "Vierling"
    if ist_full_house(hand, anzahl_werte, paargroesse, drillinggroesse):
        return "Full House"
    if ist_flush(hand, anzahl_werte):
        return "Flush"
    if ist_strasse(hand, anzahl_werte, handgroesse):
        return "Straße"
    if ist_drilling(hand, anzahl_werte, drillinggroesse):
        return "Drilling"
    if ist_zwei_paar(hand, anzahl_werte, paargroesse, anzahl_paare):
        return "Zwei Paare"
    if ist_paar(hand, anzahl_werte, paargroesse):
        return "Paar"
    return "Höchste Karte"


def karte_anzeigen(
    karte: int,
    anzahl_werte: int,
    wert_namen: list[str],
    farben: list[str],
) -> str:
    wert = wert_namen[karte % anzahl_werte]
    farbe = farben[karte // anzahl_werte]
    return f"{wert} {farbe}"


def hand_anzeigen(
    hand: list[int],
    anzahl_werte: int,
    wert_namen: list[str],
    farben: list[str],
) -> None:
    print("Deine Karten:")
    for karte in hand:
        print(karte_anzeigen(karte, anzahl_werte, wert_namen, farben))


def anteil_prozent(anzahl: int, gesamt: int, prozent_basis: int) -> float:
    if gesamt == 0:
        raise ValueError("Die Gesamtanzahl muss größer als 0 sein.")
    return anzahl / gesamt * prozent_basis


def simuliere(
    runden: int,
    deckgroesse: int,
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
        hand = karten_ziehen(deckgroesse, handgroesse)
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

        beispiel = karten_ziehen(deckgroesse, handgroesse)
        hand_anzeigen(beispiel, anzahl_werte, wert_namen, farben)

        # Ternärer Operator über ein Dictionary: True/False wird zu einem Text.
        ja_nein = {True: "ja", False: "nein"}
        checks = [
            ("Paar", ist_paar(beispiel, anzahl_werte, paargroesse)),
            (
                "Zwei Paare",
                ist_zwei_paar(beispiel, anzahl_werte, paargroesse, anzahl_paare),
            ),
            ("Drilling", ist_drilling(beispiel, anzahl_werte, drillinggroesse)),
            ("Vierling", ist_vierling(beispiel, anzahl_werte, vierlinggroesse)),
            (
                "Full House",
                ist_full_house(
                    beispiel, anzahl_werte, paargroesse, drillinggroesse
                ),
            ),
            ("Flush", ist_flush(beispiel, anzahl_werte)),
            ("Straße", ist_strasse(beispiel, anzahl_werte, handgroesse)),
            (
                "Straight Flush",
                ist_straight_flush(beispiel, anzahl_werte, handgroesse),
            ),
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
            deckgroesse,
            handgroesse,
            anzahl_werte,
            paargroesse,
            anzahl_paare,
            drillinggroesse,
            vierlinggroesse,
        )

        print()
        print(f"Simulation: {runden} Spiele, Deck {deckgroesse}, Hand {handgroesse}")
        print("Gezählt wird die beste Kombination jeder Hand.")
        vergleiche = deckgroesse == literatur_deck and handgroesse == literatur_hand
        if vergleiche:
            print(f"{'Kombination':<16}{'Anzahl':>8}{'Simulation':>12}{'Literatur':>12}")
        for name in alle_kombinationen():
            anzahl = ergebnis[name]
            prozent = anteil_prozent(anzahl, runden, prozent_basis)
            if vergleiche:
                erwartet = anteil_prozent(
                    literatur_anzahl[name], literatur_gesamt, prozent_basis
                )
                # Ternärer Operator über ein Tupel: False -> 0, True -> 1.
                # Verglichen werden die angezeigten Stellen, nicht die Rohwerte.
                simuliert_text = f"{prozent:.{nachkommastellen}f}"
                literatur_text = f"{erwartet:.{nachkommastellen}f}"
                lage = ("unter oder gleich", "darüber")[
                    float(simuliert_text) > float(literatur_text)
                ]
                print(
                    f"{name:<16}{anzahl:8}{simuliert_text:>11} %"
                    f"{literatur_text:>11} %  {lage}"
                )
            else:
                simuliert_text = f"{prozent:.{nachkommastellen}f}"
                print(f"{name:<16}{anzahl:8}{simuliert_text:>11} %")
    except ValueError as fehler:
        print(f"Eingabe ungültig: {fehler}")
        sys.exit(1)
    except Exception as fehler:
        print(f"Unerwarteter Fehler: {fehler}")
        sys.exit(1)


if __name__ == "__main__":
    main()
