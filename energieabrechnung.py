#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def berechne_gas():
    print("\n=== GASABRECHNUNG ===")

    # Zählerstände
    stand_alt = float(input("Zählerstand bei Einzug (m³): ").replace(',', '.'))
    stand_neu = float(input("Aktueller Zählerstand (m³): ").replace(',', '.'))
    verbrauch_m3 = stand_neu - stand_alt

    # Umrechnungsfaktoren
    brennwert_min = float(input("Brennwert minimal (z.B. 11.4430): ").replace(',', '.'))
    brennwert_max = float(input("Brennwert maximal (z.B. 11.5270): ").replace(',', '.'))
    z_zahl = float(input("Z-Zahl/Zustandszahl (z.B. 0.9645): ").replace(',', '.'))

    brennwert_mittel = (brennwert_min + brennwert_max) / 2

    # Preise
    grundpreis_monat = float(input("Grundpreis pro Monat (€): ").replace(',', '.'))
    verbrauchspreis_kwh = float(input("Verbrauchspreis (Cent/kWh): ").replace(',', '.')) / 100

    # Abrechnungszeitraum
    monate = int(input("Anzahl Monate: "))

    # Berechnung
    verbrauch_kwh = verbrauch_m3 * brennwert_mittel * z_zahl
    kosten_verbrauch = verbrauch_kwh * verbrauchspreis_kwh
    kosten_grundpreis = grundpreis_monat * monate
    kosten_gesamt = kosten_verbrauch + kosten_grundpreis

    # Ausgabe
    print(f"\n--- Ergebnis Gas ---")
    print(f"Verbrauch: {verbrauch_m3:.3f} m³")
    print(f"Umgerechnet: {verbrauch_kwh:.1f} kWh")
    print(f"Verbrauchskosten: {kosten_verbrauch:.2f} €")
    print(f"Grundpreis ({monate} Monate): {kosten_grundpreis:.2f} €")
    print(f"Gesamtkosten Gas: {kosten_gesamt:.2f} €")

    return kosten_gesamt


def berechne_strom():
    print("\n=== STROMABRECHNUNG ===")

    # Zählerstände
    stand_alt = float(input("Zählerstand bei Einzug (kWh): ").replace(',', '.'))
    stand_neu = float(input("Aktueller Zählerstand (kWh): ").replace(',', '.'))
    verbrauch_kwh = stand_neu - stand_alt

    # Preise
    grundpreis_monat = float(input("Grundpreis pro Monat (€): ").replace(',', '.'))
    verbrauchspreis_kwh = float(input("Verbrauchspreis (Cent/kWh): ").replace(',', '.')) / 100

    # Abrechnungszeitraum
    monate = int(input("Anzahl Monate: "))

    # Berechnung
    kosten_verbrauch = verbrauch_kwh * verbrauchspreis_kwh
    kosten_grundpreis = grundpreis_monat * monate
    kosten_gesamt = kosten_verbrauch + kosten_grundpreis

    # Ausgabe
    print(f"\n--- Ergebnis Strom ---")
    print(f"Verbrauch: {verbrauch_kwh:.1f} kWh")
    print(f"Verbrauchskosten: {kosten_verbrauch:.2f} €")
    print(f"Grundpreis ({monate} Monate): {kosten_grundpreis:.2f} €")
    print(f"Gesamtkosten Strom: {kosten_gesamt:.2f} €")

    return kosten_gesamt


def main():
    print("=" * 50)
    print("ENERGIEKOSTEN-ABRECHNUNG FÜR UNTERMIETER")
    print("=" * 50)

    kosten_gas = berechne_gas()
    kosten_strom = berechne_strom()

    gesamtkosten = kosten_gas + kosten_strom

    print("\n" + "=" * 50)
    print("ZUSAMMENFASSUNG")
    print("=" * 50)
    print(f"Gas:   {kosten_gas:>10.2f} €")
    print(f"Strom: {kosten_strom:>10.2f} €")
    print("-" * 50)
    print(f"GESAMT: {gesamtkosten:>9.2f} €")
    print("=" * 50)


if __name__ == "__main__":
    main()