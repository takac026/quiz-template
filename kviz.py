otazky = [
    {
        "otazka": "Co znamená zkratka CPU?",
        "moznosti": {
            "a": "Centrální procesorová jednotka",
            "b": "Paměť počítače",
            "c": "Program pro internet",
        },
        "spravna_odpoved": "a",
    },
    {
        "otazka": "Jak se nazývá základní jednotka informace?",
        "moznosti": {
            "a": "Metr",
            "b": "Bit",
            "c": "Liter",
        },
        "spravna_odpoved": "b",
    },
    {
        "otazka": "Který program slouží k psaní textu?",
        "moznosti": {
            "a": "Textový editor",
            "b": "Kalkulačka",
            "c": "Antivirový program",
        },
        "spravna_odpoved": "a",
    },
    {
        "otazka": "Jaká je základní jednotka času?",
        "moznosti": {
            "a": "Sekunda",
            "b": "Minuta",
            "c": "Hodina",
        },
        "spravna_odpoved": "a",
    },
    {
        "otazka": "Jak se nazývá součást počítače určená k ukládání dat?",
        "moznosti": {
            "a": "Monitor",
            "b": "Klávesnice",
            "c": "Disk",
        },
        "spravna_odpoved": "c",
    },
]

jmeno = input("Zadej své jméno: ").strip()
print("Vítej, " + jmeno + "!")
print()

skore = 0
maximalni_skore = len(otazky)

# Výpis a vyhodnocení všech otázek
for polozka in otazky:
    print(polozka["otazka"])
    print("a) " + polozka["moznosti"]["a"])
    print("b) " + polozka["moznosti"]["b"])
    print("c) " + polozka["moznosti"]["c"])

    odpoved = input("Zadej písmeno odpovědi (a, b nebo c): ").strip().lower()

    if odpoved == polozka["spravna_odpoved"]:
        print("Správně!")
        skore = skore + 1
    else:
        print("Špatně!")

    print("Aktuální počet bodů: " + str(skore))
    print()

print("Získal/a jsi " + str(skore) + " ze " + str(maximalni_skore) + " bodů.")

if skore == maximalni_skore:
    print("Výborně!")
elif skore * 2 >= maximalni_skore:
    print("Dobrá práce")
else:
    print("Zkus to znovu")
