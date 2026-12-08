# 🌱 Ressourcen & nächste Schritte

## ⚖️ Ethik & Recht: bitte zuerst lesen!

- In Deutschland sind das **Ausspähen und Abfangen von Daten** und deren **Vorbereitung** strafbar
  (§§ 202a, 202b, 202c StGB). Ebenso **Computersabotage** (§ 303b StGB).
- **Goldene Regel:** Teste **nur** Systeme, die dir gehören oder für die du eine **schriftliche Erlaubnis** hast.
- Zum legalen Üben gibt es extra dafür gebaute Plattformen (siehe unten).

---

## 🎓 Kostenlose Lernplattformen

| Plattform | Wofür | Einstieg |
|-----------|-------|----------|
| **TryHackMe** | Geführte Kurse im Browser, sehr einsteigerfreundlich | Pfad *„Pre Security“*, danach *„Cyber Security 101“* |
| **OverTheWire – Bandit** | Linux-Kommandozeile spielerisch lernen | Level 0 → 10 |
| **PicoCTF** | CTF-Aufgaben für Anfänger (Krypto, Forensik, Web) | „picoGym“-Übungen |
| **Hack The Box Academy** | Strukturierte Module (teils kostenlos) | „Fundamentals“-Module |
| **CryptoHack** | Kryptografie spielerisch mit Python | „Introduction“-Kurs |
| **BSI für Bürger** | Offizielle deutsche Infos zu IT-Sicherheit | bsi.bund.de |

## 📖 Weitere Lernquellen

- **OWASP Top 10**: die 10 häufigsten Schwachstellen in Web-Anwendungen
- **YouTube**: Kanäle wie *NetworkChuck*, *John Hammond*, *David Bombal* (Englisch)
- **Python-Docs** zu `hashlib`, `secrets`, `re`, `socket`

---

## 🚀 Projektideen für danach (aufsteigend schwerer)

1. **Datei-Integritätsprüfer**: Hashes aller Dateien in einem Ordner speichern und später erkennen, ob sich etwas geändert hat.
2. **Passwort-Generator**: sichere Passwörter oder Passphrasen mit `secrets` erzeugen.
3. **Phishing-Link-Checker**: verdächtige Merkmale in URLs erkennen (z. B. `paypa1.com`, IP statt Domain, sehr lange Subdomains).
4. **Einfacher Port-Scanner** mit `socket`, **nur gegen `localhost` oder eigene Geräte!**
5. **Mini-Webanwendung mit Login** (Flask) und eigene Absicherung gegen SQL-Injection und Brute-Force.
6. **Echte Linux-Logs analysieren** (z. B. `/var/log/auth.log` auf deiner eigenen VM).

---

## 🧭 Mögliche Karrierewege (zum Reinschnuppern)

| Richtung | Was man macht |
|----------|---------------|
| **SOC-Analyst (Blue Team)** | Logs überwachen, Angriffe erkennen und darauf reagieren |
| **Penetration Tester (Red Team)** | Mit Erlaubnis Systeme angreifen, um Lücken zu finden |
| **Security Engineer** | Sichere Systeme und Netzwerke aufbauen |
| **AppSec / Secure Coding** | Sicheren Code schreiben und Code-Reviews durchführen |
| **Digitale Forensik** | Spuren nach einem Angriff analysieren |

> 💡 Gute Basis für alle Richtungen: **Linux**, **Netzwerke (TCP/IP)** und **eine Programmiersprache (Python ✅)**.

## 📜 Einsteiger-Zertifikate (später, optional)

- **CompTIA Security+**: breites Grundlagenwissen
- **Google Cybersecurity Certificate** (Coursera): sehr einsteigerfreundlich
- **eJPT** (INE): erstes praktisches Pentest-Zertifikat
