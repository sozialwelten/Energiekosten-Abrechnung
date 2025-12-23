# Energiekosten-Abrechnung

Einfaches Python-Script zur Berechnung von Gas- und Stromkosten für Untermieter.

## Features

- Gasabrechnung mit automatischer Umrechnung von m³ in kWh (Brennwert & Z-Zahl)
- Stromabrechnung
- Interaktive Konsoleneingabe
- Übersichtliche Zusammenfassung der Gesamtkosten

## Installation

```bash
git clone https://github.com/sozialwelten/Energiekosten-Abrechnung.git
cd Energiekosten-Abrechnung
```

Keine zusätzlichen Dependencies erforderlich - funktioniert mit Standard-Python 3.

## Verwendung

```bash
python energieabrechnung.py
```

Das Script führt dich durch alle benötigten Eingaben:
- Zählerstände (alt und neu)
- Brennwert und Z-Zahl (für Gas)
- Grund- und Verbrauchspreise
- Abrechnungszeitraum in Monaten

## Beispiel

```
=== GASABRECHNUNG ===
Zählerstand bei Einzug (m³): 16043.226
Aktueller Zählerstand (m³): 17377
...

GESAMTKOSTEN: 2860.93 €
```

## Lizenz

GPL-3.0

## Autor

Michael Karbacher