# 🔐 SecureCheck – Ein kleines Sicherheits-Toolkit in Python

Ein Übungsprojekt für den **Einstieg in Cybersecurity**. Du baust Schritt für Schritt
ein Python-Programm mit fünf Modulen und lernst dabei die wichtigsten Grundlagen
der IT-Sicherheit kennen, ganz praktisch mit Code.

> ⚠️ **Wichtig:** Dieses Projekt ist rein **defensiv** und zum Lernen gedacht.
> Teste alles nur mit **deinen eigenen Daten** und auf **deinem eigenen Rechner**.
> Siehe auch `04_ressourcen_und_naechste_schritte.md` → Ethik & Recht.

---

## 🎯 Lernziele

Nach dem Projekt kannst du:

- erklären, was ein **sicheres Passwort** ausmacht, und es automatisch bewerten
- Passwörter **richtig speichern** (Hashing + Salt statt Klartext)
- verstehen, wie **Verschlüsselung** grundsätzlich funktioniert und warum einfache Verfahren unsicher sind
- **Log-Dateien auswerten** und einen Brute-Force-Angriff erkennen
- erklären, was **Ports** sind, und deinen eigenen Rechner nach offenen Ports **scannen**
- deine Python-Kenntnisse (Klassen, Methoden, Dateien, Module) sicher anwenden

## 🧩 Die fünf Module

| # | Modul | Klasse | Thema |
|---|-------|--------|-------|
| 1 | Passwort-Checker | `PasswordChecker` | Passwortstärke, Entropie |
| 2 | Hashing & Salt | `PasswordVault` | sichere Passwortspeicherung |
| 3 | Klassische Verschlüsselung | `CaesarCipher`, `VigenereCipher` | Kryptografie-Grundlagen, Brute-Force |
| 4 | Log-Analyse | `LogAnalyzer` | Angriffserkennung (Blue Team / SOC) |
| 5 | Port-Scanner | `PortScanner` | Netzwerk-Grundlagen, TCP, Ports |

## 📁 Dateien in diesem Ordner

| Datei | Inhalt |
|-------|--------|
| `README.md` | Dieser Überblick |
| `00_plan.md` | **Dein Fahrplan:** wie du Schritt für Schritt vorgehst |
| `01_grundlagen.md` | Wichtige Begriffe einfach erklärt |
| `02_aufgaben.md` | Die konkreten Aufgaben für alle fünf Module |
| `03_beispiel_logdatei.md` | Beispiel-Logdaten für Modul 4 |
| `04_ressourcen_und_naechste_schritte.md` | Lernplattformen, Ethik & Recht, Ideen für danach |
| `05_lernpfad_parrot_os.md` | **Großer Lernpfad** mit Checkboxen: Linux, Netzwerk, Tools auf Parrot OS |

## 🗂️ Vorgeschlagene Ordnerstruktur (die baust du selbst auf)

```
cybersecurity-uebung/
├── README.md
├── 00_plan.md
├── 01_grundlagen.md
├── 02_aufgaben.md
├── 03_beispiel_logdatei.md
├── 04_ressourcen_und_naechste_schritte.md
├── 05_lernpfad_parrot_os.md
└── securecheck/              ← hier kommt dein Code hin
    ├── password_checker.py   (Modul 1)
    ├── password_vault.py     (Modul 2)
    ├── ciphers.py            (Modul 3)
    ├── log_analyzer.py       (Modul 4)
    ├── port_scanner.py       (Modul 5)
    ├── main.py               (Menü, das alles verbindet)
    └── data/
        ├── common_passwords.txt
        └── auth.log
```

## 🚀 Los geht's

1. Lies `00_plan.md`, damit du weißt, wie du vorgehst.
2. Lies `01_grundlagen.md`, damit du die Begriffe kennst.
3. Starte mit **Modul 1** in `02_aufgaben.md`.
4. Hake parallel deinen Fortschritt in `05_lernpfad_parrot_os.md` ab.

Viel Erfolg! 💪
